---
title: " 专题：公式/单位与算例核验（MQTT/TLS）"
description: "核验协议计算公式（CRC/校验和/换算/airtime）与单位，避免量纲错误；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：公式/单位与算例核验（MQTT/TLS）

「 专题：公式/单位与算例核验（MQTT/TLS）」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-009）。本页按公式/单位与算例核验组织：验收命令为 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…`，通过标准为「公式变量/单位/条件齐全」，核验日期 2026-12-16；算例口径种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759）。

## 事实速查与参数表：专题：公式/单位与算例核验…（D14-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D14-new-009 |
| 主题焦点 | 核验协议计算公式（CRC/校验和/换算/airtime）与单位，避免量纲错误；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 +… · 记录 D14-new-009 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D14-new-009 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D14-new-009 |
| 主验证命令 | `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…` · 记录 D14-new-009 |
| 验收指标 | 公式变量/单位/条件齐全 · 记录 D14-new-009 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D14-new-009 |

## 参数、时序与日志速查：专题：公式/单位与算例核验（MQTT…（D14-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D14-new-009） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-009 的版本、链接与复查周期 |

## 可核验事实清单（D14-new-009）

- **事实 1：** 公式要写清变量定义、单位与边界条件（如 SF7/BW125 Tsym=1.024 ms）。（D14-new-009）
- **事实 2：** CRC/校验和要求初值、多项式、反射、最终异或与字节序完整定义。（D14-new-009）
- **事实 3：** 算例给可执行脚本或手算过程，结果与抓包/工具输出一致。（D14-new-009）
- **事实 4：** 注意单位换算（ms/µs、kHz/MHz、dBm/mW、字节/bit）与整数除法舍入。（D14-new-009）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D14-new-009）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D14-new-009）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D14-new-009）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D14-new-009）
- **事实 9：** 核验协议计算公式（CRC/校验和/换算/airtime）与单位，避免量纲错误：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D14-new-009）
- **事实 10：** 种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759）（D14-new-009）

## 工程边界与上下文：专题：公式/单位与算例核验…（D14-new-009）

围绕「 专题：公式/单位与算例核验（MQTT/TLS）」（记录 D14-new-009），工程对象是 MQTT 3.1.1/5 over TLS 联网与重连，本轮用公式/单位与算例核验把现象、证据与验收拆成可复跑步骤，种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759）。（记录 S5026-9736/1） 把正常与异常现象都转为可判定条目，并保存到 MQTT 3.1.1/5 over TLS 联网与重连的证据目录；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…。（记录 S5026-9736/2）

对 D14-new-009 的验收而言，明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填；核对通过后登记 S5026-9736。本页证据要求写明：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1，并据此记录 S5026-9736。现场记录要点：典型故障现象：CONNACK 0x05 not authorized；填写时附上 D14-new-009 与编号 S5026-9736。

从风险控制角度，典型故障现象：TLS 握手失败 -0x7280/cert verify failed；在 D14-new-009 中把它写成失败注入或回归用例（S5026-9736）。结合公式/单位与算例核验，日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280；若与预期不符，按 S5026-9736 回到原始证据定位（D14-new-009）。本页 S5026-9736 复算样例：0x2502（CRC16）、114 B 载荷、-61 dBm、2 s、1146/346 token、USD 0.000759，记录于 D14-new-009。

执行顺序采用单变量：先记录基线 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「 专题：公式/单位与算例核验（MQTT/TLS）」）。（记录 S5026-9736/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S5026-9736/4）

具体到 D14-new-009：日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0。结合公式/单位与算例核验，公式变量/单位/条件齐全；若与预期不符，按 S5026-9736 回到原始证据定位（D14-new-009）。本页证据要求写明：测试边界值（0、最大、溢出）与舍入，并据此记录 S5026-9736。本页 D14-new-009 的种子算例（S5026-9736）：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（USD 0.000759）。

本页 D14-new-009 处理「 专题：公式/单位与算例核验（MQTT/TLS）」，对象锁定为 MQTT 3.1.1/5 over TLS 联网与重连，方法以公式/单位与算例核验为主线，先固定种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759）。（记录 S5026-9736/5） 本页 S5026-9736 复算样例：0x2502（CRC16）、114 B 载荷、-61 dBm、2 s、1146/346 token、USD 0.000759，记录于 D14-new-009。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「 专题：公式/单位与算例核验（MQTT/TLS）」）。（记录 S5026-9736/6）

复核清单第 D14-new-009 项：CRC/校验和要求初值、多项式、反射、最终异或与字节序完整定义。（D14-new-009）（编号 S5026-9736）（补充：见「 专题：公式/单位与算例核验（MQTT/TLS）」）。面向 MQTT 3.1.1/5 over TLS 联网与重连，注意单位换算（ms/µs、kHz/MHz、dBm/mW、字节/bit）与整数除法舍入。（D14-new-009）；若偏差超阈值，按 D14-new-009 的步骤回退（S5026-9736）。复核清单第 D14-new-009 项：Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D14-new-009）（编号 S5026-9736）（补充：见「 专题：公式/单位与算例核验（MQTT/TLS）」）。

## 交付要点（8 条）（D14-new-009）

1. **范围与完成定义。** 「 专题：公式/单位与算例核验（MQTT/TLS）」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法公式/单位与算例核验，禁止把示例值当实测，任何范围外优化另立任务。记录 D14-new-009：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法公式/单位与算例核验，验收命令 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 verify-formula-unit，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D14-new-009：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D14-new-009：先执行 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖公式变量/单位/条件齐全与异常路径；保留 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D14-new-009）：公式变量/单位/条件齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-new-009）：bit/byte 混淆；次级风险整数除法截断未舍入。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D14-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D14-new-009）：下次重跑 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D14-new-009）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与公式/单位与算例核验的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-009）。

```bash
python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125 --payload 20
python3 -c 'print(2**7/125e3*1000)'
tshark -r lora.pcap -V | head  # 若无解析器则用脚本核对
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759）
sha256sum evidence_D14-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-009）

```json
{
  "topic": "verify-formula-unit",
  "domain": "mqtt-tls",
  "steps": [
    "列出公式变量与单位。",
    "用独立脚本/工具计算并与样例核对。"
  ],
  "checks": [
    "公式变量/单位/条件齐全",
    "脚本算例可复现",
    "边界测试通过"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D14-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：公式/单位与算例核验（MQTT/TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「 专题：公式/单位与算例核验（MQTT/TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「 专题：公式/单位与算例核验（MQTT/TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「 专题：公式/单位与算例核验（MQTT/TLS…」核对：公式变量/单位/条件齐全 | 是否满足「公式变量/单位/条件齐全」 | 命令 `python3 tools/calc_verify.py --formula… | 通过 / 需复核（D14-new-009） |
| 检查维度 5 | 「 专题：公式/单位与算例核验（MQTT/TLS…」核对：脚本算例可复现 | 是否满足「脚本算例可复现」 | 命令 `python3 tools/calc_verify.py --formula… | 通过 / 需复核（D14-new-009） |

## 时间窗口与预算（D14-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1146 token / 输出约 346 token | 按示例单价折算 USD 0.000759；种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -61 dBm，帧长 114 B，CRC16=0x2502 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D14-new-009）

- **误区 1：** 把「bit/byte 混淆」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-009）。纠正：整数除法截断未舍入（记录 D14-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D14-new-009）。纠正：CRC 初值/异或/Poly 写错（记录 D14-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖整数除法截断未舍入，必须保留失败输出与 diff（D14-new-009）。纠正：超量程未处理（记录 D14-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5026 示例：帧长 114 B、CRC16=0x2502、RSSI -61 dBm、退避 2 s、输入约 1146 token/输出约 346 token（示例单价折算 USD 0.000759） 仅作口径说明，上板需仪器与环境记录（D14-new-009）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D14-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-009）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D14-new-009）。

## 核对清单（D14-new-009）

- [ ] 公式变量/单位/条件齐全（D14-new-009）
- [ ] 脚本算例可复现（D14-new-009）
- [ ] 边界测试通过（D14-new-009）
- [ ] 工具结果一致（D14-new-009）
- [ ] 连续在线 24 h 无异常重连（D14-new-009）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D14-new-009）
- [ ] 已保存 `python3 tools/calc_verify.py --formula airtime --sf 7 --bw 125…` 的原始输出、退出码与版本/日期（2026-12-16…（D14-new-009）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D14-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-009）

## 关联页面（D14-new-009）

- 配套深化页：[r05-deepen-009-verify-formula-unit-automation.md](r05-deepen-009-verify-formula-unit-automation.md)
- 同模块关联：[r05-004-verify-error-code.md](r05-004-verify-error-code.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与访问日期（D14-new-009）

以下来源用于「 专题：公式/单位与算例核验（MQTT/TLS）」 口径核对（记录 D14-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-009）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-009）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-009）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-009）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-009）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-009）

---

**上一篇**：[API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收](./r05-008-verify-api-signature.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP项目多来源交叉核验指南](./r05-010-verify-cross-source.md)
