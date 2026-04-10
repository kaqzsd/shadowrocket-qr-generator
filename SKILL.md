# 📱 Shadowrocket 二维码生成技能

## 技能信息
- **名称**: shadowrocket-qr
- **描述**: 生成 Shadowrocket 兼容的二维码，支持完整服务器配置信息
- **触发词**: `生成二维码` / `Shadowrocket 二维码` / `小火箭二维码` / `ss 二维码` / `转换二维码`

## 标准流程

### 1. 收集服务器信息
需要以下信息：
- **节点名** (必填): 如 `my-node`
- **地区** (可选): 如 `Japan`、`USA`
- **服务器 IP** (必填): 如 `192.168.1.1`
- **端口** (必填): 如 `8388`
- **加密方式** (必填): 如 `chacha20-ietf-poly1305`
- **密码** (必填): 如 `mypassword`

### 2. 生成 Shadowrocket URL 格式
```python
import base64
import qrcode

# 配置信息（请替换为你的实际配置）
method = "chacha20-ietf-poly1305"
password = "mypassword"
ip = "192.168.1.1"
port = "8388"
node = "my-node"
country = "Japan"  # 可选

# Base64 编码：加密方式：密码@IP:端口
userinfo = f"{method}:{password}@{ip}:{port}"
userinfo_b64 = base64.b64encode(userinfo.encode()).decode()

# 完整 URL 格式
if country:
    url = f"ss://{userinfo_b64}#{country} {node}"
else:
    url = f"ss://{userinfo_b64}#{node}"
```

### 3. 生成二维码
```python
# 创建二维码
qr = qrcode.QRCode(
    version=9,  # 固定版本 9 (53×53 矩阵)
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # 30% 容错
    box_size=10,  # 每模块 10 像素
    border=4,  # 4 模块白边
)
qr.add_data(url)
qr.make(fit=True)

# 生成图片
img = qr.make_image(fill_color="black", back_color="white")
img.save('/tmp/qr-shadowrocket.png')
```

### 4. 发送到飞书
```json
{
  "action": "send",
  "channel": "feishu",
  "media": "~/.openclaw/media/inbound/qr-shadowrocket.png",
  "message": "✅ Shadowrocket 二维码已生成\n\n**配置信息**:\n- 节点：my-node\n- 地区：Japan\n- 服务器：192.168.1.1:8388\n- 加密：chacha20-ietf-poly1305\n- 密码：mypassword"
}
```

## 完整代码实现

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Shadowrocket 二维码生成器
生成符合 RFC 5819 标准的 Shadowsocks 二维码
"""

import base64
import qrcode
import sys
import os

def generate_shadowrocket_qr(method, password, ip, port, node, country=None, output_path=None):
    """
    生成 Shadowrocket 二维码
    
    Args:
        method: 加密方式 (如 chacha20-ietf-poly1305)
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
        output_path = f"/tmp/qr-{node}.png"
    
    img.save(output_path)
    
    return url, output_path


if __name__ == "__main__":
    # 示例用法（请替换为你的实际配置）
    url, path = generate_shadowrocket_qr(
        method="chacha20-ietf-poly1305",
        password="mypassword",
        ip="192.168.1.1",
        port="8388",
        node="my-node",
        country="Japan",
        output_path="/tmp/qr-my-node.png"
    )
    
    print(f"✅ 二维码已生成")
    print(f"URL: {url}")
    print(f"路径：{path}")
```

## 使用示例

### 示例 1: 完整配置
**用户输入**:
```
my-node Japan 192.168.1.1 8388 chacha20-ietf-poly1305 mypassword
生成二维码
```

**处理流程**:
1. 解析服务器信息
2. 生成 ss:// URL
3. 创建二维码图片
4. 发送到飞书

**输出**:
```
✅ Shadowrocket 二维码已生成

**配置信息**:
- 节点：my-node
- 地区：Japan
- 服务器：192.168.1.1:8388
- 加密：chacha20-ietf-poly1305
- 密码：mypassword

[二维码图片]
```

### 示例 2: 仅 URL 转换
**用户输入**:
```
ss://Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTpwYXNzQDE5Mi4xNjguMS4xOTo4Mzg4#Japan my-node
转换为二维码
```

**处理流程**:
1. 直接使用提供的 URL
2. 生成二维码
3. 发送图片

### 示例 3: 批量生成
**用户输入**:
```
批量生成二维码：
my-node1 Japan 192.168.1.1 8388 chacha20-ietf-poly1305 password1
my-node2 USA 192.168.1.2 8389 chacha20-ietf-poly1305 password2
```

**处理流程**:
1. 解析多行配置
2. 逐个生成二维码
3. 打包发送或分别发送

## 格式标准

### Shadowrocket 支持的 URL 格式
```
ss://base64(加密方式：密码@IP:端口)#备注名称
```

### 关键参数
| 参数 | 值 | 说明 |
|------|-----|------|
| version | 9 | 固定版本 9 (53×53 矩阵) |
| error_correction | H | 30% 容错率 (最高) |
| box_size | 10 | 每模块 10 像素 |
| border | 4 | 4 模块白边 |

### 注意事项
1. ✅ Base64 编码不要有换行符（使用 `-w0` 或 `encode().decode()`）
2. ✅ URL 必须包含 `ss://` 前缀
3. ✅ 地区名放在节点名前，用空格分隔
4. ✅ 使用高容错率确保扫描成功率
5. ✅ 二维码尺寸适中（约 400×400px）

## 依赖安装
```bash
pip3 install qrcode[pil]
```

## 文件路径规范
- **临时文件**: `/tmp/qr-{节点名}.png`
- **飞书发送**: `~/.openclaw/media/inbound/qr-{节点名}.png`

## 错误处理
1. 如果缺少必填信息，提示用户补充
2. 如果格式错误，提供正确的格式示例
3. 如果生成失败，尝试降低版本或使用自动适配

---

**最后更新**: 2026-04-10  
**版本**: 1.0  
**作者**: 虾仔 🦐