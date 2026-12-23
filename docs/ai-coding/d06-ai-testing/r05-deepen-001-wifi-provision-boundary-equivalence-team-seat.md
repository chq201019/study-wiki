---
title: "深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 2131 DHCP · https://www.rfc-editor.org/rfc/rfc2131.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移

「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-001）。本页按边界值与等价类测试组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894）。

## 输入与约束锚点：深化：Wi-Fi STA/AP…（D06-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D06-deepen-001 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D06-deepen-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D06-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D06-deepen-001 |
| 验收指标 | 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。· 记录 D06-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D06-deepen-001 |

## 现场速查卡：深化：Wi-Fi STA/AP 配网与断连…（D06-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D06-deepen-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-001 的版本、链接与复查周期 |

## 核验事实列表（D06-deepen-001）

- **事实 1：** 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-deepen-001）
- **事实 2：** 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-deepen-001）
- **事实 3：** 数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-deepen-001）
- **事实 4：** 每个边界用例写明输入、期望输出/错误码与来源（规范条款或手册章节）。（D06-deepen-001）
- **事实 5：** 用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-deepen-001）
- **事实 6：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D06-deepen-001）
- **事实 7：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D06-deepen-001）
- **事实 8：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D06-deepen-001）
- **事实 9：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-deepen-001）
- **事实 10：** 种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894）（D06-deepen-001）

## 工程边界与上下文：深化：Wi-Fi STA/AP…（D06-deepen-001）

把「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位…」当作一次可复跑的小工程（D06-deepen-001）：对象 Wi-Fi STA/AP 配网与断连，关键约束 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，并用边界值与等价类测试固定变量。（记录 S6164-0984/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S6164-0984/2）

本页证据要求写明：10 次上电自动重连 ≥9 次成功且 <15 s，并据此记录 S6164-0984。本页证据要求写明：从规范提取输入域与边界点，并据此记录 S6164-0984。记录 D06-deepen-001 的关键前提：运行并将失败用例转为回归测试；对应 S6164-0984 的证据文件。

结合 Wi-Fi STA/AP 配网与断连的现场条件，等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-deepen-001）；在 D06-deepen-001 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S6164-0984（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。针对边界值与等价类测试的落地：数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-deepen-001）；把 D06-deepen-001 的判定结果写入 S6164-0984。本页 D06-deepen-001 的种子算例（S6164-0984）：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（USD 0.000894）。

执行顺序采用单变量：先记录基线 `idf.py set-target esp32s3 && idf.py menuconfig`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。（记录 S6164-0984/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D06-deepen-001 记录不得只留结论。（记录 S6164-0984/4）

复核 D06-deepen-001 时逐字确认：用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-deepen-001）（S6164-0984）。结合 Wi-Fi STA/AP 配网与断连的现场条件，ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。（D06-deepen-001）；在 D06-deepen-001 中以 `idf.py set-target esp32s3 && idf.py menuconfig` 复验并登记 S6164-0984（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。复核清单第 D06-deepen-001 项：WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D06-deepen-001）（编号 S6164-0984）。对 D06-deepen-001 的预算口径（S6164-0984）：输入 884 token、输出 524 token、折算 USD 0.000894；伴随 0x19D4/52 B/-44 dBm/16 s 的复算参数。

D06-deepen-001 把「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位…」当作可验证工程：对象 Wi-Fi STA/AP 配网与断连，方法边界值与等价类测试，预算口径种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894）。（记录 S6164-0984/5） 本页 S6164-0984 复算样例：0x19D4（CRC16）、52 B 载荷、-44 dBm、16 s、884/524 token、USD 0.000894，记录于 D06-deepen-001。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。（记录 S6164-0984/6）

具体到 D06-deepen-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE。把上述事实落到 Wi-Fi STA/AP 配网与断连场景：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认），最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D06-deepen-001 / S6164-0984）（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。围绕 D06-deepen-001，典型故障现象：sta 反复 disconnect reason=201/202；该条对应记录编号 S6164-0984。

## 操作要点（8 条）（D06-deepen-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py set-target esp32s3 && idf.py menuconfig` 的退出码/摘要，再决定是否修改配置或代码。记录 D06-deepen-001：对象 Wi-Fi STA/AP 配网与断连，方法边界值与等价类测试，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 wifi-provision-boundary-equivalence-team-seat，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894） 仅用于说明计算口径。核验口径 D06-deepen-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D06-deepen-001：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-deepen-001）：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D06-deepen-001）：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；次级风险目标 AP 仅 5 GHz 或信道不在 1–13 范围。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894） 记录。边界记录（D06-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-deepen-001）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D06-deepen-001）

以下命令按 Wi-Fi STA/AP 配网与断连与边界值与等价类测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-001）（补充：见「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计——团队席位、成本与退出迁移」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894）
sha256sum evidence_D06-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-001）

```python
# 测试方法：边界值与等价类测试；对象：Wi-Fi STA/AP 配网与断连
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

## 判定矩阵与证据（D06-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节… | 是否满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值… | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-deepen-001） |
| 检查维度 5 | 「深化：Wi-Fi STA/AP 配网与断连…」核对：协议边界示例：MQTT Remaining Length 127… | 是否满足「协议边界示例：MQTT Remaining Length 127/128/16383…」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D06-deepen-001） |

## 成本与时间口径（D06-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 884 token / 输出约 524 token | 按示例单价折算 USD 0.000894；种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -44 dBm，帧长 52 B，CRC16=0x19D4 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D06-deepen-001）

- **误区 1：** 把「只测正常值不测最大/超长/非法；期望值照抄实现而非规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D06-deepen-001）。纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D06-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖目标 AP 仅 5 GHz 或信道不在 1–13 范围，必须保留失败输出与 diff（D06-deepen-001）。纠正：握手兼容性或信号弱导致 reason 15/204（记录 D06-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6164 示例：帧长 52 B、CRC16=0x19D4、RSSI -44 dBm、退避 16 s、输入约 884 token/输出约 524 token（示例单价折算 USD 0.000894） 仅作口径说明，上板需仪器与环境记录（D06-deepen-001）。纠正：只测正常值不测最大/超长/非法；期望值照抄实现而非规范（记录 D06-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-001）。纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D06-deepen-001）。

## 交付前自查（D06-deepen-001）

- [ ] 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-deepen-001）
- [ ] 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-deepen-001）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D06-deepen-001）
- [ ] 日志无 reason 201/202 连续刷屏（D06-deepen-001）
- [ ] 获取 IP 后 DNS A 记录查询 rcode=0（D06-deepen-001）
- [ ] SoftAP 页面 3 s 内返回 HTTP 200（D06-deepen-001）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D06-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-001）

## 关联阅读（D06-deepen-001）

- 基础页：[r05-001-wifi-provision-boundary-equivalence.md](r05-001-wifi-provision-boundary-equivalence.md)
- 同模块关联：[r05-deepen-003-wifi-provision-property-mutation-upgrade-regression.md](r05-deepen-003-wifi-provision-property-mutation-upgrade-regression.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-deepen-001）

以下来源用于「深化：Wi-Fi STA/AP 配网与断连边界值与等价类测试…」 口径核对（记录 D06-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-001）

---

**上一篇**：[OTA 升级项目弱网与 Flaky 治理清单](./r05-025-ota-update-weaknet-flaky.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构循环模板：Wi-Fi 配网验证矩阵——审计证据、合规与许可](./r05-deepen-002-wifi-provision-tdd-red-green-audit-license.md)
