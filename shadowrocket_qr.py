#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Shadowrocket 二维码生成器
生成符合 RFC 5819 标准的 Shadowsocks 二维码

用法:
    python3 shadowrocket_qr.py "节点名 地区 IP 端口 加密 密码"
    python3 shadowrocket_qr.py "my-node Japan 192.168.1.1 8388 chacha20-ietf-poly1305 mypassword"
"""

import base64
import qrcode
import sys
import os
import re

def parse_server_info(text):
    """
    解析服务器信息
    
    支持格式:
    1. 空格分隔：节点名 地区 IP 端口 加密 密码
    2. Tab 分隔：节点名\t地区\tIP\t端口\t加密\t密码
    3. URL 格式：ss://...
    """
    # 检查是否是 ss:// URL
    if text.strip().startswith('ss://'):
        return {'url': text.strip()}
    
    # 尝试 Tab 分隔
    if '\t' in text:
        parts = [p.strip() for p in text.split('\t')]
        if len(parts) >= 6:
            return {
                'node': parts[0],
                'country': parts[1],
                'ip': parts[2],
                'port': parts[3],
                'method': parts[4],
                'password': parts[5]
            }
    
    # 尝试空格分隔
    parts = text.split()
    if len(parts) >= 6:
        return {
            'node': parts[0],
            'country': parts[1],
            'ip': parts[2],
            'port': parts[3],
            'method': parts[4],
            'password': parts[5]
        }
    
    return None


def generate_shadowrocket_qr(method, password, ip, port, node, country=None, output_path=None):
    """
    生成 Shadowrocket 二维码
    
    Args:
        method: 加密方式
        password: 密码
        ip: 服务器 IP
        port: 端口
        node: 节点名称
        country: 地区 (可选)
        output_path: 输出路径 (可选)
    
    Returns:
        url: 生成的 ss:// URL
        path: 二维码图片路径
    """
    # 生成 Base64 编码的用户信息
    userinfo = f"{method}:{password}@{ip}:{port}"
    userinfo_b64 = base64.b64encode(userinfo.encode()).decode()
    
    # 生成完整 URL
    if country:
        url = f"ss://{userinfo_b64}#{country} {node}"
    else:
        url = f"ss://{userinfo_b64}#{node}"
    
    # 创建二维码
    qr = qrcode.QRCode(
        version=9,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    # 生成图片
    img = qr.make_image(fill_color="black", back_color="white")
    
    # 保存路径
    if output_path is None:
        safe_node = re.sub(r'[^\w\-]', '_', node)
        output_path = f"/tmp/qr-{safe_node}.png"
    
    img.save(output_path)
    
    return url, output_path


def main():
    if len(sys.argv) < 2:
        print("❌ 请提供服务器信息")
        print("\n用法:")
        print("  python3 shadowrocket_qr.py \"节点名 地区 IP 端口 加密 密码\"")
        print("\n示例:")
        print('  python3 shadowrocket_qr.py "my-node Japan 192.168.1.1 8388 chacha20-ietf-poly1305 mypassword"')
        sys.exit(1)
    
    # 解析输入
    input_text = ' '.join(sys.argv[1:])
    info = parse_server_info(input_text)
    
    if not info:
        print("❌ 无法解析服务器信息")
        print("请确保格式正确：节点名 地区 IP 端口 加密 密码")
        sys.exit(1)
    
    # 如果是直接提供的 URL
    if 'url' in info:
        url = info['url']
        # 创建二维码
        qr = qrcode.QRCode(
            version=9,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        output_path = "/tmp/qr-shadowrocket.png"
        img.save(output_path)
        print(f"✅ 二维码已生成")
        print(f"URL: {url}")
        print(f"路径：{output_path}")
    else:
        # 生成二维码
        url, path = generate_shadowrocket_qr(
            method=info['method'],
            password=info['password'],
            ip=info['ip'],
            port=info['port'],
            node=info['node'],
            country=info.get('country'),
            output_path=None
        )
        
        print(f"✅ Shadowrocket 二维码已生成")
        print(f"\nURL: {url}")
        print(f"路径：{path}")
        print(f"\n配置信息:")
        print(f"  节点：{info['node']}")
        print(f"  地区：{info.get('country', 'N/A')}")
        print(f"  服务器：{info['ip']}:{info['port']}")
        print(f"  加密：{info['method']}")
        print(f"  密码：{info['password']}")


if __name__ == "__main__":
    main()