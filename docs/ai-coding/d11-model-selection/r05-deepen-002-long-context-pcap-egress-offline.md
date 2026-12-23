---
title: "深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r05-002-long-context-pcap.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口、代理与离线回退

「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-deepen-002）。本页按网络出口、代理与离线回退组织：验收命令为 `tshark -r cap.pcap -q -z conv,tcp | head -30`，通过标准为「输入有结构摘要与帧号」，核验日期 2026-12-16；算例口径种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087）。

## 事实与参数锚点：深化：MQTT 3.1.1/5 over…（D11-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D11-deepen-002 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度… · 记录 D11-deepen-002 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D11-deepen-002 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D11-deepen-002 |
| 主验证命令 | `tshark -r cap.pcap -q -z conv,tcp \| head -30` · 记录 D11-deepen-002 |
| 验收指标 | 输入有结构摘要与帧号 · 记录 D11-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D11-deepen-002 |

## 协议字段与现象速查：深化：MQTT 3.1.1/5 over…（D11-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D11-deepen-002） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-deepen-002 的版本、链接与复查周期 |

## 可核验事实（10 条）（D11-deepen-002）

- **事实 1：** 把 pcap 转成会话摘要与关键帧字段（tshark -T fields），不要直接塞二进制或整段 hex。（D11-deepen-002）
- **事实 2：** 按时间窗/流 ID 分段，每段附前后 10 s 上下文与统计，再汇总跨段结论。（D11-deepen-002）
- **事实 3：** 长上下文仍有注意力衰减，关键证据放开头/结尾并编号，要求逐条引用。（D11-deepen-002）
- **事实 4：** 核算输入 token（例如 10k 行日志约 100k+ token）与成本，先聚合再送入模型。（D11-deepen-002）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D11-deepen-002）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D11-deepen-002）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D11-deepen-002）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D11-deepen-002）
- **事实 9：** 长上下文模型处理抓包摘要/长日志时的窗口、裁剪与分段策略：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-deepen-002）
- **事实 10：** 种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087）（D11-deepen-002）

## 对象拆解与边界：深化：MQTT 3.1.1/5 over…（D11-deepen-002）

对「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口…」而言（D11-deepen-002），最省时间的顺序是先核对明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按网络出口、代理与离线回退执行并保留 `tshark -r cap.pcap -q -z conv,tcp | head -30` 的原始输出。（记录 S1333-9394/1） 执行顺序采用单变量：先记录基线 `tshark -r cap.pcap -q -z conv,tcp | head -30`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S1333-9394/2）

检查 D11-deepen-002 时不要漏掉：长上下文模型处理抓包摘要/长日志时的窗口、裁剪与分段策略：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-deepen-002）；把它对应到编号 S1333-9394 的命令输出。记录 D11-deepen-002 的关键前提：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填；对应 S1333-9394 的证据文件。具体到 D11-deepen-002：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1。

在 MQTT 3.1.1/5 over TLS 联网与重连任务里，Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志，随后用 D11-deepen-002/S1333-9394 的记录对照预期。从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，典型故障现象：TLS 握手失败 -0x7280/cert verify failed；D11-deepen-002 的复跑结果记入 S1333-9394。对 D11-deepen-002 的预算口径（S1333-9394）：输入 1653 token、输出 493 token、折算 USD 0.001087；伴随 0xA6A5/21 B/-53 dBm/8 s 的复算参数。

风险前置检查：把 pcap 整文件当文本输入；同时避免关键帧被截断/无帧号。两项都要写成失败注入或回归用例（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口、代理与离线回退」）。（记录 S1333-9394/3） 记录 D11-deepen-002 的下一步：按 `tshark -r cap.pcap -q -z conv,tcp | head -30` 复跑并保存输出；若仍失败，把把 pcap 整文件当文本输入写成最小反例。（记录 S1333-9394/4）

把以下内容写入 D11-deepen-002 的复现记录：日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280（S1333-9394）。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0，与 S1333-9394 对应的日志/抓包时间窗一并归档（D11-deepen-002）。复核 D11-deepen-002 时逐字确认：token 估算在预算内（S1333-9394）。本页 S1333-9394 复算样例：0xA6A5（CRC16）、21 B 载荷、-53 dBm、8 s、1653/493 token、USD 0.001087，记录于 D11-deepen-002。

围绕「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口…」（记录 D11-deepen-002），工程对象是 MQTT 3.1.1/5 over TLS 联网与重连，本轮用网络出口、代理与离线回退把现象、证据与验收拆成可复跑步骤，种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087）。（记录 S1333-9394/5） 记录 D11-deepen-002/S1333-9394 的示例参数：21 B 帧、0xA6A5 校验、-53 dBm、8 s 退避、1653/493 token（USD 0.001087）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 MQTT 3.1.1/5 over TLS 联网与重连故障先读本页清单避免重复踩坑（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口、代理与离线回退」）。（记录 S1333-9394/6）

在 D11-deepen-002 的证据表中补一行：按流与时间窗切段，生成摘要（编号 S1333-9394）。从风险控制角度，把 pcap 转成会话摘要与关键帧字段（tshark -T fields），不要直接塞二进制或整段 hex。（D11-deepen-002）；在 D11-deepen-002 中把它写成失败注入或回归用例（S1333-9394）。记录 D11-deepen-002 的关键前提：长上下文仍有注意力衰减，关键证据放开头/结尾并编号，要求逐条引用。（D11-deepen-002）；对应 S1333-9394 的证据文件。

## 交付要点（8 条）（D11-deepen-002）

1. **范围与完成定义。** 「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口…」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法网络出口、代理与离线回退，禁止把示例值当实测，任何范围外优化另立任务。记录 D11-deepen-002：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法网络出口、代理与离线回退，验收命令 `tshark -r cap.pcap -q -z conv,tcp | head -30`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `tshark -r cap.pcap -q -z conv,tcp | head -30` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 long-context-pcap-egress-offline，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D11-deepen-002：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D11-deepen-002：先执行 `tshark -r cap.pcap -q -z conv,tcp | head -30` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖输入有结构摘要与帧号与异常路径；保留 `tshark -r cap.pcap -q -z conv,tcp | head -30` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D11-deepen-002）：输入有结构摘要与帧号；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D11-deepen-002）：把 pcap 整文件当文本输入；次级风险关键帧被截断/无帧号。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D11-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D11-deepen-002）：下次重跑 `tshark -r cap.pcap -q -z conv,tcp | head -30`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D11-deepen-002）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D11-deepen-002）。

```bash
tshark -r cap.pcap -q -z conv,tcp | head -30
tshark -r cap.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number -e tcp.stream -e tcp.len | head -40
python3 tools/token_estimate.py summary.txt
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087）
sha256sum evidence_D11-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-deepen-002）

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

## 检查维度对照（D11-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：MQTT 3.1.1/5 over TLS…」核对：输入有结构摘要与帧号 | 是否满足「输入有结构摘要与帧号」 | 命令 `tshark -r cap.pcap -q -z conv,tcp \| head… | 通过 / 需复核（D11-deepen-002） |
| 检查维度 5 | 「深化：MQTT 3.1.1/5 over TLS…」核对：结论可定位到帧/包 | 是否满足「结论可定位到帧/包」 | 命令 `tshark -r cap.pcap -q -z conv,tcp \| head… | 通过 / 需复核（D11-deepen-002） |

## token/重试预算表（D11-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1653 token / 输出约 493 token | 按示例单价折算 USD 0.001087；种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 21 B，CRC16=0xA6A5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D11-deepen-002）

- **误区 1：** 把「把 pcap 整文件当文本输入」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-deepen-002）。纠正：关键帧被截断/无帧号（记录 D11-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D11-deepen-002）。纠正：超出窗口静默截断（记录 D11-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖关键帧被截断/无帧号，必须保留失败输出与 diff（D11-deepen-002）。纠正：忽略时间对齐（记录 D11-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1333 示例：帧长 21 B、CRC16=0xA6A5、RSSI -53 dBm、退避 8 s、输入约 1653 token/输出约 493 token（示例单价折算 USD 0.001087） 仅作口径说明，上板需仪器与环境记录（D11-deepen-002）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D11-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-deepen-002）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D11-deepen-002）。

## 核对清单（D11-deepen-002）

- [ ] 输入有结构摘要与帧号（D11-deepen-002）
- [ ] 结论可定位到帧/包（D11-deepen-002）
- [ ] token 估算在预算内（D11-deepen-002）
- [ ] 分段汇总无遗漏（D11-deepen-002）
- [ ] 连续在线 24 h 无异常重连（D11-deepen-002）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D11-deepen-002）
- [ ] 已保存 `tshark -r cap.pcap -q -z conv,tcp | head -30` 的原始输出、退出码与版本/日期（2026-12-16）（D11-deepen-002）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D11-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-deepen-002）

## 相关条目（D11-deepen-002）

- 基础页：[r05-002-long-context-pcap.md](r05-002-long-context-pcap.md)
- 同模块关联：[r05-deepen-009-latency-cost-match-cross-tool.md](r05-deepen-009-latency-cost-match-cross-tool.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 引用来源与核验（D11-deepen-002）

以下来源用于「深化：MQTT 3.1.1/5 over TLS…」 口径核对（记录 D11-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口、代理与离线回退」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-002）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-002）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-002）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-002）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-002）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-002）

---

**上一篇**：[本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团](./r05-deepen-001-local-vs-cloud-protocol-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱](./r05-deepen-003-quantization-tradeoff-capture-perm.md)
