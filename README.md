# 📱 Shadowrocket 二维码生成器

快速生成 Shadowrocket 兼容的二维码，支持完整的 Shadowsocks 配置信息。

## 🚀 快速使用

### 方式 1: 直接调用脚本
```bash
python3 shadowrocket_qr.py "my-node Japan 192.168.1.1 8388 chacha20-ietf-poly1305 mypassword"
```

### 方式 2: 在聊天中触发
发送以下任意触发词 + 服务器信息：
- `生成二维码`
- `Shadowrocket 二维码`
- `小火箭二维码`
- `ss 二维码`
- `转换二维码`

**示例**:
```
my-node Japan 192.168.1.1 8388 chacha20-ietf-poly1305 mypassword
生成二维码
```

## 📋 输入格式

支持多种格式：

### 格式 1: 空格分隔
```
节点名 地区 IP 端口 加密 密码
my-node Japan 192.168.1.1 8388 chacha20-ietf-poly1305 mypassword
```

### 格式 2: Tab 分隔
```
my-node	Japan	192.168.1.1	8388	chacha20-ietf-poly1305	mypassword
```

### 格式 3: 直接提供 URL
```
ss://Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTpwYXNzQDE5Mi4xNjguMS4xOTo4Mzg4I0phcGFuIG15LW5vZGU=
转换为二维码
```

## 🎯 输出标准

### 二维码参数
| 参数 | 值 | 说明 |
|------|-----|------|
| 版本 | 9 | 固定 53×53 矩阵 |
| 容错率 | H (30%) | 最高容错 |
| 模块尺寸 | 10px | 每模块 10 像素 |
| 边距 | 4 | 4 模块白边 |
| 总尺寸 | ~530×530px | 适合手机扫描 |

### URL 格式
```
ss://base64(加密方式：密码@IP:端口)#地区 节点名
```

## 📦 依赖安装

```bash
pip3 install qrcode[pil]
```

## 📁 文件结构

```
shadowrocket-qr-generator/
├── SKILL.md              # 技能文档
├── shadowrocket_qr.py    # Python 脚本
└── README.md            # 使用说明
```

## 🔧 高级用法

### 批量生成
```bash
# 创建批量配置文件
cat > servers.txt << EOF
my-node1 Japan 192.168.1.1 8388 chacha20-ietf-poly1305 password1
my-node2 USA 192.168.1.2 8389 chacha20-ietf-poly1305 password2
EOF

# 逐行处理
while IFS= read -r line; do
    python3 shadowrocket_qr.py "$line"
done < servers.txt
```

### 自定义输出路径
```python
from shadowrocket_qr import generate_shadowrocket_qr

url, path = generate_shadowrocket_qr(
    method="chacha20-ietf-poly1305",
    password="mypassword",
    ip="192.168.1.1",
    port="8388",
    node="my-node",
    country="Japan",
    output_path="/path/to/output.png"
)
```

## ✅ 验证测试

生成后可通过以下方式验证：

### 1. 解码二维码
```bash
# 使用 zbarimg
zbarimg -q --raw /tmp/qr-my-node.png

# 或使用 Python
python3 -c "
from pyzbar import pyzbar
from PIL import Image
img = Image.open('/tmp/qr-my-node.png')
decoded = pyzbar.decode(img)
print(decoded[0].data.decode())
"
```

### 2. 验证 URL 格式
```bash
# 提取并解码 Base64 部分
echo "Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTpwYXNzQDE5Mi4xNjguMS4xOTo4Mzg4" | base64 -d
# 应输出：chacha20-ietf-poly1305:password@192.168.1.1:8388
```

## ⚠️ 常见问题

### Q: 扫描后只显示节点名，没有服务器信息？
**A**: 确保 URL 格式正确，Base64 编码部分应包含 `加密：密码@IP:端口`

### Q: Shadowrocket 无法导入？
**A**: 检查 URL 是否以 `ss://` 开头，Base64 编码是否正确

### Q: 二维码扫描失败？
**A**: 
- 尝试提高容错率（已使用最高的 H 级 30%）
- 增加模块尺寸（box_size）
- 确保打印/显示清晰

## 📝 更新日志

- **2026-04-10 v1.0**: 初始版本
  - ✅ 支持标准 Shadowrocket URL 格式
  - ✅ 自动 Base64 编码
  - ✅ 高容错率二维码
  - ✅ 支持地区信息显示

---

**作者**: 虾仔 🦐  
**最后更新**: 2026-04-10