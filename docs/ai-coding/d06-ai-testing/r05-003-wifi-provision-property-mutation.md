---
title: "Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战"
description: "Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant）的属性测试与变异测试：测试边界、参数化用例…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战

「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-003）。本页按属性测试与变异测试组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态（补充：见「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」）。」，核验日期 2026-12-16；算例口径种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589）。

## 场景锚点与输入事实：Wi-Fi STA/AP 配网与断连的属…（D06-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-new-003 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连（ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant… · 记录 D06-new-003 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-new-003 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-new-003 |
| 验收指标 | 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。· 记录 D06-new-003 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-new-003 |

## 关键字段与命令速查表：Wi-Fi STA/AP 配网与断连的属性测…（D06-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-new-003） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-003 的版本、链接与复查周期 |

## 具体事实（10 项）（D06-new-003）

- **事实 1：** 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-new-003）
- **事实 2：** 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-003）
- **事实 3：** 随机种子固定并记录，失败时输出最小反例（shrinking）便于复现。（D06-new-003）
- **事实 4：** 属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-new-003）
- **事实 5：** 变异存活说明断言不足或缺少边界用例，应补测试而非忽略。（D06-new-003）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-new-003）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-new-003）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-new-003）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-new-003）
- **事实 10：** 种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589）（D06-new-003）

## 适用场景与风险边界：Wi-Fi STA/AP 配网与断连的属…（D06-new-003）

D06-new-003 把「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法属性测试与变异测试，预算口径种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589）。（记录 S6345-5774/1） 关键参数包括 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，寄存器/协议字段涉及 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S6345-5774/2）

将目标 AP 仅 5 GHz 或信道不在 1–13 范围列为 D06-new-003 的必填证据（编号 S6345-5774）。复核清单第 D06-new-003 项：握手兼容性或信号弱导致 reason 15/204（编号 S6345-5774）。记录 D06-new-003 的关键前提：变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%；对应 S6345-5774 的证据文件。

执行属性测试与变异测试时注意：10 次上电自动重连 ≥9 次成功且 <15 s；最终由 D06-new-003 的清单核验（S6345-5774）。针对属性测试与变异测试的落地：列出模块不变量与输入生成器；把 D06-new-003 的判定结果写入 S6345-5774。对 D06-new-003 的预算口径（S6345-5774）：输入 1065 token、输出 225 token、折算 USD 0.000589；伴随 0x23F9/113 B/-60 dBm/1 s 的复算参数（补充：见「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」）。

团队复用时把本页的检查清单和模板放入 Wi-Fi STA/AP 配网与断连的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」）。（记录 S6345-5774/3） 本页 D06-new-003 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S6345-5774/4）

复核清单第 D06-new-003 项：注入变异体运行测试套件统计杀死率（编号 S6345-5774）。执行属性测试与变异测试时注意：变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-003）；最终由 D06-new-003 的清单核验（S6345-5774）。现场记录要点：属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-new-003）；填写时附上 D06-new-003 与编号 S6345-5774。对 D06-new-003 的预算口径（S6345-5774）：输入 1065 token、输出 225 token、折算 USD 0.000589；伴随 0x23F9/113 B/-60 dBm/1 s 的复算参数（补充：见「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」）。

把「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」当作一次可复跑的小工程（D06-new-003）：对象 Wi-Fi STA/AP 配网与断连，关键约束 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，并用属性测试与变异测试固定变量。（记录 S6345-5774/5） 本页 D06-new-003 的种子算例（S6345-5774）：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（USD 0.000589）。完成后把本页 D06-new-003 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6345-5774/6）

在 D06-new-003 的证据表中补一行：ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-new-003）（编号 S6345-5774）。从 Wi-Fi STA/AP 配网与断连的观测点出发，2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz（补充：见「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」）。（D06-new-003）；D06-new-003 的复跑结果记入 S6345-5774。工作底稿里应保留这一条：种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589）（D06-new-003）（D06-new-003 / S6345-5774）。

## 方法要点（8 条）（D06-new-003）

1. **范围与完成定义。** 「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」的第一约束是边界：对象 Wi-Fi STA/AP 配网与断连，方法属性测试与变异测试，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-new-003：对象 Wi-Fi STA/AP 配网与断连，方法属性测试与变异测试，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 wifi-provision-property-mutation，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。核验口径 D06-new-003：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D06-new-003：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-new-003）：属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-new-003）：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D06-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py set-target esp32s3 && idf.py menuconfig` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-new-003）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D06-new-003）

以下命令按 Wi-Fi STA/AP 配网与断连与属性测试与变异测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-003）（补充：见「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589）
sha256sum evidence_D06-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-003）

```python
# 测试方法：属性测试与变异测试；对象：Wi-Fi STA/AP 配网与断连
CASES = [
    ("happy_path", "10 次上电自动重连 ≥9 次成功且 <15 s", True),
    ("boundary_max", "日志无 reason 201/202 连续刷屏", True),
    ("bad_input", "获取 IP 后 DNS A 记录查询 rcode=0", False),
    ("weak_net", "关闭 AP 电源 → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 检查维度对照（D06-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi STA/AP 配网与断连的属性测试与变异…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「Wi-Fi STA/AP 配网与断连的属性测试与变异…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「Wi-Fi STA/AP 配网与断连的属性测试与变异…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「Wi-Fi STA/AP 配网与断连的属性测试与变异…」核对：属性测试用随机输入验证不变量：如 decode(encode(x)… | 是否满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-new-003） |
| 检查维度 5 | 「Wi-Fi STA/AP 配网与断连的属性测试与变异…」核对：变异测试通过故意改错代码（运算符/边界/常量… | 是否满足「变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-new-003） |

## 资源与成本口径（D06-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1065 token / 输出约 225 token | 按示例单价折算 USD 0.000589；种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 113 B，CRC16=0x23F9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D06-new-003）

- **误区 1：** 把「随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-003）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D06-new-003）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-new-003）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6345 示例：帧长 113 B、CRC16=0x23F9、RSSI -60 dBm、退避 1 s、输入约 1065 token/输出约 225 token（示例单价折算 USD 0.000589） 仅作口径说明，上板需仪器与环境记录（D06-new-003）。纠正：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率（记录 D06-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-003）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-new-003）。

## 核对清单（D06-new-003）

- [ ] 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-new-003）
- [ ] 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-new-003）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-new-003）
- [ ] 日志无 reason 201/202 连续刷屏（D06-new-003）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-new-003）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-new-003）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D06-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-003）

## 关联页面（D06-new-003）

- 配套深化页：[r05-deepen-003-wifi-provision-property-mutation-upgrade-regression.md](r05-deepen-003-wifi-provision-property-mutation-upgrade-regression.md)
- 同模块关联：[r05-006-ble-gatt-boundary-equivalence.md](r05-006-ble-gatt-boundary-equivalence.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与核验日期（D06-new-003）

以下来源用于「Wi-Fi STA/AP 配网与断连的属性测试与变异测试实战」 口径核对（记录 D06-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）

---

**上一篇**：[TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵](./r05-002-wifi-provision-tdd-red-green.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从用例到证据：Wi-Fi 配网集成测试与抓包回放](./r05-004-wifi-provision-integration-replay.md)
