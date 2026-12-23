---
title: "深化：面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕 OpenAI Codex Cloud 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 MQTT 3.1.1/5 over TLS 联网与重连调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-003-tool-03-mcp-perm.md"
fact_card: true
sources:
  - "Codex 文档 · https://developers.openai.com/codex/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI Codex · https://openai.com/codex/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对——审计证据、合规与许可

「深化：面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「OpenAI Codex Cloud（MQTT 3.1.1/5 over TLS 联网与重连场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-003）。本页按审计证据、合规与许可组织：验收命令为 `在任务框 @仓库 发起，选择分支与环境变量`，通过标准为「核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057）。

## 输入与约束锚点：深化：面向联网固件团队的 OpenAI…（D01-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex Cloud（MQTT 3.1.1/5 over TLS 联网与重连场景） · 记录 D01-deepen-003 |
| 主题焦点 | 审计证据、合规与许可：围绕 OpenAI Codex Cloud 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 MQTT 3.1.1/5 over TLS 联网与重连调试 · 记录 D01-deepen-003 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D01-deepen-003 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D01-deepen-003 |
| 主验证命令 | `在任务框 @仓库 发起，选择分支与环境变量` · 记录 D01-deepen-003 |
| 验收指标 | 核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D01-deepen-003 |

## 关键字段与命令速查表：深化：面向联网固件团队的 OpenAI…（D01-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D01-deepen-003） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-003 的版本、链接与复查周期 |

## 事实与参数记录（D01-deepen-003）

- **事实 1：** 工具身份：OpenAI Codex Cloud 属于云端异步编码代理，厂商 OpenAI，适用版本 2026-12 当前在线版（D01-deepen-003）
- **事实 2：** 计费事实：包含在 ChatGPT Plus/Pro/Business/Enterprise 的 Codex 用量中，按任务与代码库规模消耗额度；超额或 API 模式按官网计费。（D01-deepen-003）
- **事实 3：** 许可事实：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束。（D01-deepen-003）
- **事实 4：** 数据条款：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定，私有仓库需显式授权。（D01-deepen-003）
- **事实 5：** 上下文限制：每个任务在隔离容器中运行，上下文从仓库检出与任务说明构建；并行任务数受套餐配额限制。（D01-deepen-003）
- **事实 6：** 平台与模型：Web 与 ChatGPT 侧入口，可连接 GitHub 仓库；任务以分支/PR 形式返回，支持解释与测试输出。（D01-deepen-003）
- **事实 7：** 命令示例：`在任务框 @仓库 发起，选择分支与环境变量；可在界面查看执行日志并提交 PR，无本地 CLI 命令。`（D01-deepen-003）
- **事实 8：** 权限与沙箱：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。（D01-deepen-003）
- **事实 9：** 补充能力与网络调试映射：支持环境配置（setup 脚本、环境变量）与并行任务；适合把明确的小任务异步分派后人工审 PR。；本页角度审计证据、合规与许可，场景 MQTT 3.1.1/5 over TLS 联网与重连（D01-deepen-003）
- **事实 10：** 官方来源：Codex 文档 https://developers.openai.com/codex/；核验日期 2026-12-16（D01-deepen-003）

## 场景拆解与工程边界：深化：面向联网固件团队的 OpenAI…（D01-deepen-003）

本页 D01-deepen-003 处理「深化：面向联网固件团队的 OpenAI Codex Cloud MCP…」，对象锁定为 OpenAI Codex Cloud（MQTT 3.1.1/5 over TLS 联网与重连场景），方法以审计证据、合规与许可为主线，先固定种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057）（补充：见「深化：面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对——审计证据、合规与许可」）。（记录 S1313-1100/1） 每条结论都对应 Codex 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D01-deepen-003）。（记录 S1313-1100/2）

本页证据要求写明：固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16，并据此记录 S1313-1100。复核 D01-deepen-003 时逐字确认：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志（S1313-1100）。在 D01-deepen-003 的证据表中补一行：典型故障现象：TLS 握手失败 -0x7280/cert verify failed（编号 S1313-1100）。

结合审计证据、合规与许可，典型故障现象：每 90 s 断线重连；若与预期不符，按 S1313-1100 回到原始证据定位（D01-deepen-003）。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00，最终以 `在任务框 @仓库 发起，选择分支与环境变量` 输出复核（D01-deepen-003 / S1313-1100）（补充：见「深化：面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对——审计证据、合规与许可」）。对 D01-deepen-003 的预算口径（S1313-1100）：输入 1633 token、输出 473 token、折算 USD 0.001057；伴随 0x24D1/121 B/-88 dBm/8 s 的复算参数。

如果 Codex 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S1313-1100/3） 验收以「核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S1313-1100/4）

现场核对项（D01-deepen-003）：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff，同时保留 S1313-1100 的原始输出。针对审计证据、合规与许可的落地：未做 SNTP 时间同步导致证书有效期检查失败；把 D01-deepen-003 的判定结果写入 S1313-1100。在 D01-deepen-003 的核查（编号 S1313-1100）中，核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）。本页 S1313-1100 复算样例：0x24D1（CRC16）、121 B 载荷、-88 dBm、8 s、1633/473 token、USD 0.001057，记录于 D01-deepen-003。

本页 D01-deepen-003 处理「深化：面向联网固件团队的 OpenAI Codex Cloud MCP…」，对象锁定为 OpenAI Codex Cloud（MQTT 3.1.1/5 over TLS 联网与重连场景），方法以审计证据、合规与许可为主线，先固定种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057）（补充：见「深化：面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对——审计证据、合规与许可」）。（记录 S1313-1100/5） 记录 D01-deepen-003/S1313-1100 的示例参数：121 B 帧、0x24D1 校验、-88 dBm、8 s 退避、1633/473 token（USD 0.001057）。完成后把本页 D01-deepen-003 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1313-1100/6）

检查 D01-deepen-003 时不要漏掉：只读/写操作权限分级并测试拒绝越界；把它对应到编号 S1313-1100 的命令输出。从风险控制角度，核对官方文档、版本与价格/许可字段；在 D01-deepen-003 中把它写成失败注入或回归用例（S1313-1100）。复核 D01-deepen-003 时逐字确认：用网络调试任务验证命令与输出（S1313-1100）。

## 落地步骤要点（8 条）（D01-deepen-003）

1. **范围与完成定义。** 处理「深化：面向联网固件团队的 OpenAI Codex Cloud MCP…」时先固定完成定义：以 `在任务框 @仓库 发起，选择分支与环境变量` 复跑并满足「核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 OpenAI Codex Cloud（MQTT 3.1.1/5 over TLS 联网与重连场景），不顺手修改无关模块。记录 D01-deepen-003：对象 OpenAI Codex Cloud（MQTT 3.1.1/5 over TLS 联网与重连场景），方法审计证据、合规与许可，验收命令 `在任务框 @仓库 发起，选择分支与环境变量`。
2. **输入证据与上下文。** 把 Codex 文档的适用版本、章节与本地 `在任务框 @仓库 发起，选择分支与环境变量` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-03-mcp-perm-audit-license，来源锚点 Codex 文档，算例/预算种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-deepen-003：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-deepen-003：先执行 `在任务框 @仓库 发起，选择分支与环境变量` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-deepen-003）：核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。；次级风险：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…。两者都应写成反例/失败注入并加入回归集。反例记录（D01-deepen-003）：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。；次级风险代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `在任务框 @仓库 发起，选择分支与环境变量` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-deepen-003）：下次重跑 `在任务框 @仓库 发起，选择分支与环境变量`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D01-deepen-003）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-003）（补充：见「深化：面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对——审计证据、合规与许可」）。

```bash
在任务框 @仓库 发起，选择分支与环境变量
可在界面查看执行日志并提交 PR，无本地 CLI 命令。
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
# 证据保存与校验：种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057）
sha256sum evidence_D01-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-003）

```json
{
  "tool": "OpenAI Codex Cloud",
  "version": "2026-12 当前在线版",
  "aspect": "审计证据、合规与许可",
  "price_reviewed_at": "2026-12-16",
  "permission": "云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。",
  "data_terms": "代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定，私有仓库需显式授权。",
  "limit": "每个任务在隔离容器中运行，上下文从仓库检出与任务说明构建；并行任务数受套餐配额限制。"
}
```

## 风险与证据矩阵（D01-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向联网固件团队的 OpenAI Codex…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：面向联网固件团队的 OpenAI Codex…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：面向联网固件团队的 OpenAI Codex…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：面向联网固件团队的 OpenAI Codex…」核对：核验 OpenAI Codex Cloud 官方价格/版本/许可… | 是否满足「核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款…」 | 命令 `在任务框 @仓库 发起，选择分支与环境变量` 输出/日志 | 通过 / 需复核（D01-deepen-003） |
| 检查维度 5 | 「深化：面向联网固件团队的 OpenAI Codex…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `在任务框 @仓库 发起，选择分支与环境变量` 输出/日志 | 通过 / 需复核（D01-deepen-003） |

## 预算、重试与时间口径（D01-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1633 token / 输出约 473 token | 按示例单价折算 USD 0.001057；种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 121 B，CRC16=0x24D1 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D01-deepen-003）

- **误区 1：** 把「云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-003）。纠正：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…（记录 D01-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：Codex 文档的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D01-deepen-003）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D01-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和…，必须保留失败输出与 diff（D01-deepen-003）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1313 示例：帧长 121 B、CRC16=0x24D1、RSSI -88 dBm、退避 8 s、输入约 1633 token/输出约 473 token（示例单价折算 USD 0.001057） 仅作口径说明，上板需仪器与环境记录（D01-deepen-003）。纠正：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。（记录 D01-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-003）。纠正：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…（记录 D01-deepen-003）。

## 验收核对表（D01-deepen-003）

- [ ] 核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-003）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-003）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-003）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-003）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-003）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-003）
- [ ] 已保存 `在任务框 @仓库 发起，选择分支与环境变量` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-003）
- [ ] 已核对 Codex 文档的适用版本/章节并标注来源（D01-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-003）

## 关联页面（D01-deepen-003）

- 基础页：[r05-003-tool-03-mcp-perm.md](r05-003-tool-03-mcp-perm.md)
- 同模块关联：[r05-deepen-024-tool-24-handoff-mcp-perm.md](r05-deepen-024-tool-24-handoff-mcp-perm.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与访问日期（D01-deepen-003）

以下来源用于「深化：面向联网固件团队的 OpenAI Codex Cloud…」 口径核对（记录 D01-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex 文档：[https://developers.openai.com/codex/](https://developers.openai.com/codex/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）
- OpenAI Codex：[https://openai.com/codex/](https://openai.com/codex/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）
- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）

---

**上一篇**：[OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收](./r05-deepen-002-tool-02-capture-perm-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回](./r05-deepen-004-tool-04-routing-context-upgrade-regression.md)
