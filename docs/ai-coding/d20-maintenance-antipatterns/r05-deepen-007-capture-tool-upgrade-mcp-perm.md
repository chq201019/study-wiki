---
title: "深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d20-maintenance-antipatterns/r05-007-capture-tool-upgrade.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发

「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-deepen-007）。本页按 MCP 工具权限与数据外发组织：验收命令为 `tshark --version | head -3`，通过标准为「版本与基线记录」，核验日期 2026-12-16；算例口径种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053）。

## 输入与约束锚点：深化：MQTT 3.1.1/5 over…（D20-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D20-deepen-007 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度… · 记录 D20-deepen-007 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D20-deepen-007 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D20-deepen-007 |
| 主验证命令 | `tshark --version \| head -3` · 记录 D20-deepen-007 |
| 验收指标 | 版本与基线记录 · 记录 D20-deepen-007 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D20-deepen-007 |

## 参数、时序与日志速查：深化：MQTT 3.1.1/5 over…（D20-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D20-deepen-007） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-deepen-007 的版本、链接与复查周期 |

## 10 条具体事实（D20-deepen-007）

- **事实 1：** 升级前记录版本与关键 pcap 解码结果基线。（D20-deepen-007）
- **事实 2：** 升级后对比解析字段/过滤器语法/默认行为（如字段改名、pcapng 默认）。（D20-deepen-007）
- **事实 3：** 更新脚本/命令模板与依赖版本锁定。（D20-deepen-007）
- **事实 4：** 保留旧版本容器用于复现历史分析。（D20-deepen-007）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D20-deepen-007）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D20-deepen-007）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D20-deepen-007）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D20-deepen-007）
- **事实 9：** Wireshark/tshark/tcpdump/编译器升级后的兼容性与解析差异：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D20-deepen-007）
- **事实 10：** 种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053）（D20-deepen-007）

## 场景说明与限制条件：深化：MQTT 3.1.1/5 over…（D20-deepen-007）

「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP…」是 D20-deepen-007 的核心记录：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 MCP 工具权限与数据外发，所有数值均标注来源/测试条件，种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053）。（记录 S0926-4856/1） 风险前置检查：升级后过滤器语法失效；同时避免字段名/层级变化导致脚本崩。两项都要写成失败注入或回归用例（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发」）。（记录 S0926-4856/2）

现场核对项（D20-deepen-007）：典型故障现象：CONNACK 0x05 not authorized，同时保留 S0926-4856 的原始输出。复核清单第 D20-deepen-007 项：典型故障现象：每 90 s 断线重连（编号 S0926-4856）。复核清单第 D20-deepen-007 项：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00（编号 S0926-4856）。

从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0；D20-deepen-007 的复跑结果记入 S0926-4856。针对 MCP 工具权限与数据外发的落地：关键 pcap 解码 diff 审核；把 D20-deepen-007 的判定结果写入 S0926-4856。编号 S0926-4856（D20-deepen-007）的算例条件：CRC16=0x2E3E，帧长 94 B，信号 -86 dBm，重试退避 2 s，预算 1246+566 token（USD 0.001053）。

事实依据来自 OASIS MQTT 3.1.1 规范与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发」）。（记录 S0926-4856/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D20-deepen-007 记录不得只留结论。（记录 S0926-4856/4）

记录 D20-deepen-007 的关键前提：修复脚本/过滤器兼容问题；对应 S0926-4856 的证据文件。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，升级后对比解析字段/过滤器语法/默认行为（如字段改名、pcapng 默认）。（D20-deepen-007）；在 D20-deepen-007 中以 `tshark --version | head -3` 复验并登记 S0926-4856。对 D20-deepen-007 而言，保留旧版本容器用于复现历史分析。（D20-deepen-007），这是后续判定与回归的依据（S0926-4856）。本页 S0926-4856 复算样例：0x2E3E（CRC16）、94 B 载荷、-86 dBm、2 s、1246/566 token、USD 0.001053，记录于 D20-deepen-007。

阅读「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP…」（D20-deepen-007）前先确认明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按 MCP 工具权限与数据外发收集证据并运行 `tshark --version | head -3`。（记录 S0926-4856/5） 本页 D20-deepen-007 的种子算例（S0926-4856）：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（USD 0.001053）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发」）。（记录 S0926-4856/6）

围绕 D20-deepen-007，Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D20-deepen-007）；该条对应记录编号 S0926-4856。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发」）。（D20-deepen-007），与 S0926-4856 对应的日志/抓包时间窗一并归档（D20-deepen-007）。将种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053）（D20-deepen-007） 列为 D20-deepen-007 的必填证据（编号 S0926-4856）。

## 方法要点（8 条）（D20-deepen-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tshark --version | head -3` 的退出码/摘要，再决定是否修改配置或代码。记录 D20-deepen-007：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 MCP 工具权限与数据外发，验收命令 `tshark --version | head -3`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `tshark --version | head -3` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 capture-tool-upgrade-mcp-perm，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D20-deepen-007：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D20-deepen-007：先执行 `tshark --version | head -3` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖版本与基线记录与异常路径；保留 `tshark --version | head -3` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D20-deepen-007）：版本与基线记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D20-deepen-007）：升级后过滤器语法失效；次级风险字段名/层级变化导致脚本崩。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053） 记录。边界记录（D20-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tshark --version | head -3` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D20-deepen-007）：下次重跑 `tshark --version | head -3`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D20-deepen-007）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D20-deepen-007）（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发」）。

```bash
tshark --version | head -3
tcpdump --version | head -2
tshark -r baseline.pcap -T json > after.json && diff <(jq -S . before.json) <(jq -S . after.json) | head
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053）
sha256sum evidence_D20-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-deepen-007）

```json
{
  "topic": "capture-tool-upgrade",
  "domain": "mqtt-tls",
  "steps": [
    "记录当前版本与基线解析输出。",
    "升级测试环境并对比差异。"
  ],
  "checks": [
    "版本与基线记录",
    "关键 pcap 解码 diff 审核",
    "脚本兼容修复"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D20-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：MQTT 3.1.1/5 over TLS…」核对：版本与基线记录 | 是否满足「版本与基线记录」 | 命令 `tshark --version \| head -3` 输出/日志 | 通过 / 需复核（D20-deepen-007） |
| 检查维度 5 | 「深化：MQTT 3.1.1/5 over TLS…」核对：关键 pcap 解码 diff 审核 | 是否满足「关键 pcap 解码 diff 审核」 | 命令 `tshark --version \| head -3` 输出/日志 | 通过 / 需复核（D20-deepen-007） |

## 预算与权限边界表（D20-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1246 token / 输出约 566 token | 按示例单价折算 USD 0.001053；种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 94 B，CRC16=0x2E3E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D20-deepen-007）

- **误区 1：** 把「升级后过滤器语法失效」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-deepen-007）。纠正：字段名/层级变化导致脚本崩（记录 D20-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D20-deepen-007）。纠正：默认解析行为变化未发现（记录 D20-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖字段名/层级变化导致脚本崩，必须保留失败输出与 diff（D20-deepen-007）。纠正：未锁版本不可复现（记录 D20-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 926 示例：帧长 94 B、CRC16=0x2E3E、RSSI -86 dBm、退避 2 s、输入约 1246 token/输出约 566 token（示例单价折算 USD 0.001053） 仅作口径说明，上板需仪器与环境记录（D20-deepen-007）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D20-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-deepen-007）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D20-deepen-007）。

## 验收检查清单（D20-deepen-007）

- [ ] 版本与基线记录（D20-deepen-007）
- [ ] 关键 pcap 解码 diff 审核（D20-deepen-007）
- [ ] 脚本兼容修复（D20-deepen-007）
- [ ] 版本锁定（D20-deepen-007）
- [ ] 连续在线 24 h 无异常重连（D20-deepen-007）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D20-deepen-007）
- [ ] 已保存 `tshark --version | head -3` 的原始输出、退出码与版本/日期（2026-12-16）（D20-deepen-007）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D20-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-deepen-007）

## 相关条目（D20-deepen-007）

- 基础页：[r05-007-capture-tool-upgrade.md](r05-007-capture-tool-upgrade.md)
- 同模块关联：[r05-deepen-002-tool-version-change-weaknet-stress.md](r05-deepen-002-tool-version-change-weaknet-stress.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与核验日期（D20-deepen-007）

以下来源用于「深化：MQTT 3.1.1/5 over TLS…」 口径核对（记录 D20-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级——MCP 工具权限与数据外发」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-007）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-007）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-007）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-007）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-007）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-007）

---

**上一篇**：[过期价格/许可清理：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与](./r05-deepen-006-stale-price-license-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收——模型路由、上下文窗口与长日志](./r05-deepen-008-sdk-version-watch-routing-context.md)
