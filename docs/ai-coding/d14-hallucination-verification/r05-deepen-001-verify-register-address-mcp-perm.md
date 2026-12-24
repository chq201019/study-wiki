---
title: "深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「寄存器地址核验：MQTT/TLS 实战」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d14-hallucination-verification/r05-001-verify-register-address.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发

「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-deepen-001）。本页按 MCP 工具权限与数据外发组织：验收命令为 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head`，通过标准为「答案含型号/章节/版本」，核验日期 2026-12-16；算例口径种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766）。

## 本页信息卡：深化：寄存器地址核验：MQTT/TLS…（D14-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D14-deepen-001 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「寄存器地址核验：MQTT/TLS 实战」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-001 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D14-deepen-001 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D14-deepen-001 |
| 主验证命令 | `grep -n 'ADC_CR\\|0x0*' $IDF_PATH/components/*/include/*.h \| head` · 记录 D14-deepen-001 |
| 验收指标 | 答案含型号/章节/版本 · 记录 D14-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D14-deepen-001 |

## 寄存器与命令速查：深化：寄存器地址核验：MQTT/TLS…（D14-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D14-deepen-001） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-deepen-001 的版本、链接与复查周期 |

## 数据与来源事实（D14-deepen-001）

- **事实 1：** 核验三要素：芯片/系列型号、寄存器名与地址、位域名/位范围/访问属性。（D14-deepen-001）
- **事实 2：** 地址必须来自对应官方参考手册/头文件，注意外设基址+偏移与页切换。（D14-deepen-001）
- **事实 3：** 不要接受无型号上下文的寄存器结论，先确认手册版本（如 RM0440）。（D14-deepen-001）
- **事实 4：** 写 1 清除、只读、自清除位需核验访问属性，避免生成错误写操作。（D14-deepen-001）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D14-deepen-001）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D14-deepen-001）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D14-deepen-001）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D14-deepen-001）
- **事实 9：** 核验模型给出的寄存器地址、偏移与位域是否与对应型号手册一致：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D14-deepen-001）
- **事实 10：** 种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766）（D14-deepen-001）

## 对象拆解与边界：深化：寄存器地址核验：MQTT/TLS…（D14-deepen-001）

阅读「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」（D14-deepen-001）前先确认明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按 MCP 工具权限与数据外发收集证据并运行 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head`（补充：见「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」）。（记录 S4263-2337/1） 每条结论都对应 OASIS MQTT 3.1.1 规范的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D14-deepen-001）。（记录 S4263-2337/2）

把以下内容写入 D14-deepen-001 的复现记录：核验模型给出的寄存器地址、偏移与位域是否与对应型号手册一致：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D14-deepen-001）（S4263-2337）。将明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填列为 D14-deepen-001 的必填证据（编号 S4263-2337）。工作底稿里应保留这一条：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1（D14-deepen-001 / S4263-2337）。

结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志；在 D14-deepen-001 中以 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head` 复验并登记 S4263-2337。面向 MQTT 3.1.1/5 over TLS 联网与重连，典型故障现象：TLS 握手失败 -0x7280/cert verify failed；若偏差超阈值，按 D14-deepen-001 的步骤回退（S4263-2337）。记录 D14-deepen-001/S4263-2337 的示例参数：71 B 帧、0x7277 校验、-68 dBm、8 s 退避、383/543 token（USD 0.000766）。

团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」）。（记录 S4263-2337/3） 本页算例/预算口径：种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4263-2337/4）

对 D14-deepen-001 的验收而言，日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280；核对通过后登记 S4263-2337。面向 MQTT 3.1.1/5 over TLS 联网与重连，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0；若偏差超阈值，按 D14-deepen-001 的步骤回退（S4263-2337）。将对照官方手册或头文件核对地址与位域列为 D14-deepen-001 的必填证据（编号 S4263-2337）。本页 S4263-2337 复算样例：0x7277（CRC16）、71 B 载荷、-68 dBm、8 s、383/543 token、USD 0.000766，记录于 D14-deepen-001。

阅读「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」（D14-deepen-001）前先确认明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按 MCP 工具权限与数据外发收集证据并运行 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head`（补充：见「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」）。（记录 S4263-2337/5） 对 D14-deepen-001 的预算口径（S4263-2337）：输入 383 token、输出 543 token、折算 USD 0.000766；伴随 0x7277/71 B/-68 dBm/8 s 的复算参数。完成后把本页 D14-deepen-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4263-2337/6）

现场核对项（D14-deepen-001）：核验三要素：芯片/系列型号、寄存器名与地址、位域名/位范围/访问属性。（D14-deepen-001），同时保留 S4263-2337 的原始输出。在执行记录中补充：不要接受无型号上下文的寄存器结论，先确认手册版本（如 RM0440）。（D14-deepen-001），并由 D14-deepen-001 的验收清单核对（S4263-2337）。围绕 D14-deepen-001，MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D14-deepen-001）；该条对应记录编号 S4263-2337。

## 交付要点（8 条）（D14-deepen-001）

1. **范围与完成定义。** 「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 MCP 工具权限与数据外发，禁止把示例值当实测，任何范围外优化另立任务。记录 D14-deepen-001：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 MCP 工具权限与数据外发，验收命令 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 verify-register-address-mcp-perm，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-deepen-001：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D14-deepen-001：先执行 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D14-deepen-001）：答案含型号/章节/版本；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D14-deepen-001）：地址属于同系列其他型号；次级风险位偏移/掩码算错。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D14-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D14-deepen-001）：下次重跑 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D14-deepen-001）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D14-deepen-001）（补充：见「深化：寄存器地址核验：MQTT/TLS 实战——MCP 工具权限与数据外发」）。

```bash
grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head
pdftotext -layout rm0440.pdf - | grep -n 'ADC_CR' | head
python3 tools/regmap.py --model stm32g4 --reg ADC_CR
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766）
sha256sum evidence_D14-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-deepen-001）

```json
{
  "topic": "verify-register-address",
  "domain": "mqtt-tls",
  "steps": [
    "向模型索取来源章节/页码。",
    "对照官方手册或头文件核对地址与位域。"
  ],
  "checks": [
    "答案含型号/章节/版本",
    "地址与手册一致",
    "位域属性正确"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D14-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：寄存器地址核验：MQTT/TLS …」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：寄存器地址核验：MQTT/TLS …」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：寄存器地址核验：MQTT/TLS …」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：寄存器地址核验：MQTT/TLS …」核对：答案含型号/章节/版本 | 是否满足「答案含型号/章节/版本」 | 命令 `grep -n 'ADC_CR\\|0x0*' \$IDF_PATH/components… | 通过 / 需复核（D14-deepen-001） |
| 检查维度 5 | 「深化：寄存器地址核验：MQTT/TLS …」核对：地址与手册一致 | 是否满足「地址与手册一致」 | 命令 `grep -n 'ADC_CR\\|0x0*' \$IDF_PATH/components… | 通过 / 需复核（D14-deepen-001） |

## 预算、重试与时间口径（D14-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 383 token / 输出约 543 token | 按示例单价折算 USD 0.000766；种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -68 dBm，帧长 71 B，CRC16=0x7277 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D14-deepen-001）

- **误区 1：** 把「地址属于同系列其他型号」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-deepen-001）。纠正：位偏移/掩码算错（记录 D14-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D14-deepen-001）。纠正：只读位被写成可写（记录 D14-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖位偏移/掩码算错，必须保留失败输出与 diff（D14-deepen-001）。纠正：手册版本过旧（记录 D14-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4263 示例：帧长 71 B、CRC16=0x7277、RSSI -68 dBm、退避 8 s、输入约 383 token/输出约 543 token（示例单价折算 USD 0.000766） 仅作口径说明，上板需仪器与环境记录（D14-deepen-001）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D14-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-deepen-001）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D14-deepen-001）。

## 验收检查清单（D14-deepen-001）

- [ ] 答案含型号/章节/版本（D14-deepen-001）
- [ ] 地址与手册一致（D14-deepen-001）
- [ ] 位域属性正确（D14-deepen-001）
- [ ] 读回验证记录（D14-deepen-001）
- [ ] 连续在线 24 h 无异常重连（D14-deepen-001）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D14-deepen-001）
- [ ] 已保存 `grep -n 'ADC_CR\|0x0*' $IDF_PATH/components/*/include/*.h | head` 的原始输出、退出码与版本/日期…（D14-deepen-001）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D14-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-deepen-001）

## 参考与互链（D14-deepen-001）

- 基础页：[r05-001-verify-register-address.md](r05-001-verify-register-address.md)
- 同模块关联：[r05-deepen-007-verify-pcap-decode-failure-postmortem.md](r05-deepen-007-verify-pcap-decode-failure-postmortem.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与核验日期（D14-deepen-001）

以下来源用于「深化：寄存器地址核验：MQTT/TLS 实战——MCP…」 口径核对（记录 D14-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-001）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-001）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-001）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-001）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-001）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-001）

---

**上一篇**：[GNSS/NFC/ESP-NOW 外设联调场景下的事实核验工作流](./r05-012-fact-check-workflow.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验——模型路由、上下文窗口](./r05-deepen-002-verify-protocol-field-routing-context.md)
