---
title: "MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析"
description: "长上下文模型处理抓包摘要/长日志时的窗口、裁剪与分段策略；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "mqtt-tls", "topic/mqtt", "topic/tls"]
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

# MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析

「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-new-002）。本页按长上下文抓包分析组织：验收命令为 `tshark -r cap.pcap -q -z conv,tcp | head -30`，通过标准为「输入有结构摘要与帧号」，核验日期 2026-12-16；算例口径种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068）。

## 事实与参数锚点：MQTT 3.1.1/5 over…（D11-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D11-new-002 |
| 主题焦点 | 长上下文模型处理抓包摘要/长日志时的窗口、裁剪与分段策略；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT /… · 记录 D11-new-002 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D11-new-002 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D11-new-002 |
| 主验证命令 | `tshark -r cap.pcap -q -z conv,tcp \| head -30` · 记录 D11-new-002 |
| 验收指标 | 输入有结构摘要与帧号 · 记录 D11-new-002 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D11-new-002 |

## 寄存器与命令速查：MQTT 3.1.1/5 over TLS…（D11-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D11-new-002） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-new-002 的版本、链接与复查周期 |

## 核验事实列表（D11-new-002）

- **事实 1：** 把 pcap 转成会话摘要与关键帧字段（tshark -T fields），不要直接塞二进制或整段 hex。（D11-new-002）
- **事实 2：** 按时间窗/流 ID 分段，每段附前后 10 s 上下文与统计，再汇总跨段结论。（D11-new-002）
- **事实 3：** 长上下文仍有注意力衰减，关键证据放开头/结尾并编号，要求逐条引用。（D11-new-002）
- **事实 4：** 核算输入 token（例如 10k 行日志约 100k+ token）与成本，先聚合再送入模型。（D11-new-002）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D11-new-002）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D11-new-002）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D11-new-002）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D11-new-002）
- **事实 9：** 长上下文模型处理抓包摘要/长日志时的窗口、裁剪与分段策略：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-new-002）
- **事实 10：** 种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068）（D11-new-002）

## 问题背景与适用边界：MQTT 3.1.1/5 over…（D11-new-002）

页面 D11-new-002 面向需要交付结果的读者：核心是 MQTT 3.1.1/5 over TLS 联网与重连的长上下文抓包分析，参数按明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 核对，种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068）。（记录 S1320-6888/1） 若日志或抓包与预期不符，先复核固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 与版本信息，再调整假设（D11-new-002）。（记录 S1320-6888/2）

围绕 D11-new-002，把 pcap 整文件当文本输入；该条对应记录编号 S1320-6888。对 D11-new-002 而言，用 tshark 导出关键字段并统计包数/重传，这是后续判定与回归的依据（S1320-6888）。把以下内容写入 D11-new-002 的复现记录：给模型任务：找异常+引用帧号+给下一步命令（S1320-6888）。

针对长上下文抓包分析的落地：把 pcap 转成会话摘要与关键帧字段（tshark -T fields），不要直接塞二进制或整段 hex。（D11-new-002）；把 D11-new-002 的判定结果写入 S1320-6888（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」）。针对长上下文抓包分析的落地：长上下文仍有注意力衰减，关键证据放开头/结尾并编号，要求逐条引用。（D11-new-002）；把 D11-new-002 的判定结果写入 S1320-6888（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」）。记录 D11-new-002/S1320-6888 的示例参数：8 B 帧、0x78A8 校验、-40 dBm、1 s 退避、1640/480 token（USD 0.001068）。

把正常与异常现象都转为可判定条目，并保存到 MQTT 3.1.1/5 over TLS 联网与重连的证据目录；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」）。（记录 S1320-6888/3） 完成后把本页 D11-new-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1320-6888/4）

把以下内容写入 D11-new-002 的复现记录：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D11-new-002）（S1320-6888）。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」）。（D11-new-002），与 S1320-6888 对应的日志/抓包时间窗一并归档（D11-new-002）。工作底稿里应保留这一条：长上下文模型处理抓包摘要/长日志时的窗口、裁剪与分段策略：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-new-002）（D11-new-002 / S1320-6888）。本页 D11-new-002 的种子算例（S1320-6888）：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（USD 0.001068）。

把「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」当作一次可复跑的小工程（D11-new-002）：对象 MQTT 3.1.1/5 over TLS 联网与重连，关键约束明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，并用长上下文抓包分析固定变量。（记录 S1320-6888/5） 对 D11-new-002 的预算口径（S1320-6888）：输入 1640 token、输出 480 token、折算 USD 0.001068；伴随 0x78A8/8 B/-40 dBm/1 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」）。（记录 S1320-6888/6）

把以下内容写入 D11-new-002 的复现记录：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填（S1320-6888）。在执行记录中补充：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1，并由 D11-new-002 的验收清单核对（S1320-6888）。具体到 D11-new-002：典型故障现象：CONNACK 0x05 not authorized。

## 核心操作要点（8 条）（D11-new-002）

1. **范围与完成定义。** 处理「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」时先固定完成定义：以 `tshark -r cap.pcap -q -z conv,tcp | head -30` 复跑并满足「输入有结构摘要与帧号」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D11-new-002：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法长上下文抓包分析，验收命令 `tshark -r cap.pcap -q -z conv,tcp | head -30`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 long-context-pcap，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D11-new-002：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D11-new-002：先执行 `tshark -r cap.pcap -q -z conv,tcp | head -30` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D11-new-002）：输入有结构摘要与帧号；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D11-new-002）：把 pcap 整文件当文本输入；次级风险关键帧被截断/无帧号。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068） 记录。边界记录（D11-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D11-new-002）：下次重跑 `tshark -r cap.pcap -q -z conv,tcp | head -30`，更新来源日期与遗留项清单。

## 可执行示例与模板（D11-new-002）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与长上下文抓包分析的路径改写后执行，输出与版本需保存到证据目录（记录 D11-new-002）。

```bash
tshark -r cap.pcap -q -z conv,tcp | head -30
tshark -r cap.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number -e tcp.stream -e tcp.len | head -40
python3 tools/token_estimate.py summary.txt
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068）
sha256sum evidence_D11-new-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-new-002）

```json
{
  "topic": "long-context-pcap",
  "domain": "mqtt-tls",
  "steps": [
    "用 tshark 导出关键字段并统计包数/重传。",
    "按流与时间窗切段，生成摘要。"
  ],
  "checks": [
    "输入有结构摘要与帧号",
    "结论可定位到帧/包",
    "token 估算在预算内"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D11-new-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT 3.1.1/5 over TLS…」核对：输入有结构摘要与帧号 | 是否满足「输入有结构摘要与帧号」 | 命令 `tshark -r cap.pcap -q -z conv,tcp \| head… | 通过 / 需复核（D11-new-002） |
| 检查维度 5 | 「MQTT 3.1.1/5 over TLS…」核对：结论可定位到帧/包 | 是否满足「结论可定位到帧/包」 | 命令 `tshark -r cap.pcap -q -z conv,tcp \| head… | 通过 / 需复核（D11-new-002） |

## token/重试预算表（D11-new-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1640 token / 输出约 480 token | 按示例单价折算 USD 0.001068；种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 8 B，CRC16=0x78A8 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-new-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D11-new-002）

- **误区 1：** 把「把 pcap 整文件当文本输入」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-new-002）。纠正：关键帧被截断/无帧号（记录 D11-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D11-new-002）。纠正：超出窗口静默截断（记录 D11-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖关键帧被截断/无帧号，必须保留失败输出与 diff（D11-new-002）。纠正：忽略时间对齐（记录 D11-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1320 示例：帧长 8 B、CRC16=0x78A8、RSSI -40 dBm、退避 1 s、输入约 1640 token/输出约 480 token（示例单价折算 USD 0.001068） 仅作口径说明，上板需仪器与环境记录（D11-new-002）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D11-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-new-002）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D11-new-002）。

## 验收检查清单（D11-new-002）

- [ ] 输入有结构摘要与帧号（D11-new-002）
- [ ] 结论可定位到帧/包（D11-new-002）
- [ ] token 估算在预算内（D11-new-002）
- [ ] 分段汇总无遗漏（D11-new-002）
- [ ] 连续在线 24 h 无异常重连（D11-new-002）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D11-new-002）
- [ ] 已保存 `tshark -r cap.pcap -q -z conv,tcp | head -30` 的原始输出、退出码与版本/日期（2026-12-16）（D11-new-002）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D11-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-new-002）

## 相关页面（D11-new-002）

- 配套深化页：[r05-deepen-002-long-context-pcap-egress-offline.md](r05-deepen-002-long-context-pcap-egress-offline.md)
- 同模块关联：[r05-003-quantization-tradeoff.md](r05-003-quantization-tradeoff.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 来源与口径核对（D11-new-002）

以下来源用于「MQTT 3.1.1/5 over TLS…」 口径核对（记录 D11-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-002）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-002）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-002）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-002）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-002）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-002）

---

**上一篇**：[本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战](./r05-001-local-vs-cloud-protocol.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[量化模型精度/速度取舍——面向LwIP/TCP的操作与验收](./r05-003-quantization-tradeoff.md)
