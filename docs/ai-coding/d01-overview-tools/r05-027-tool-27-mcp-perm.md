---
title: "Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制"
description: "核验 Sourcegraph Amp 在MCP 工具权限与数据外发上的事实与边界，并映射到 MQTT 3.1.1/5 over TLS 联网与重连调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Amp 文档 · https://ampcode.com/manual · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Sourcegraph · https://sourcegraph.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制

「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」不假设读者已记住手册细节，因此把对象「Sourcegraph Amp（MQTT 3.1.1/5 over TLS 联网与重连场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-027）。本页按 MCP 工具权限与数据外发组织：验收命令为 `npm i -g @sourcegraph/amp`，通过标准为「核验 Sourcegraph Amp 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081）。

## 场景锚点与输入事实：Sourcegraph Amp 事实卡…（D01-new-027）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Sourcegraph Amp（MQTT 3.1.1/5 over TLS 联网与重连场景） · 记录 D01-new-027 |
| 主题焦点 | 核验 Sourcegraph Amp 在MCP 工具权限与数据外发上的事实与边界，并映射到 MQTT 3.1.1/5 over TLS 联网与重连调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源… · 记录 D01-new-027 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D01-new-027 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D01-new-027 |
| 主验证命令 | `npm i -g @sourcegraph/amp` · 记录 D01-new-027 |
| 验收指标 | 核验 Sourcegraph Amp 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-027 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D01-new-027 |

## 故障现象与参数对照：Sourcegraph Amp 事实卡…（D01-new-027）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D01-new-027） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-027 的版本、链接与复查周期 |

## 本页事实清单（D01-new-027）

- **事实 1：** 工具身份：Sourcegraph Amp 属于终端/IDE 编码代理，厂商 Sourcegraph，适用版本 2026-12 当前版本（D01-new-027）
- **事实 2：** 计费事实：Amp Free 档有限额度；Amp Ads 或付费档按用量/订阅计费（Lite/Pro 等，以官网为准），企业可谈定制合同。（D01-new-027）
- **事实 3：** 许可事实：专有商业软件（Sourcegraph 条款）；部分 CLI/组件开源（以仓库为准）。（D01-new-027）
- **事实 4：** 数据条款：代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离、留存与训练豁免，需核对隐私条款。（D01-new-027）
- **事实 5：** 上下文限制：专注于代码库搜索与大仓库上下文；Agent 可跨文件检索、编辑并运行命令，窗口随模型变化，支持线程共享。（D01-new-027）
- **事实 6：** 平台与模型：CLI（macOS/Linux）与 VS Code 扩展；支持多模型路由；企业可与 Sourcegraph 代码搜索集成。（D01-new-027）
- **事实 7：** 命令示例：`npm i -g @sourcegraph/amp；amp "任务"；amp --thread 继续会话；在 VS Code 中打开 Amp 侧栏；amp usage 查看用量。`（D01-new-027）
- **事实 8：** 权限与沙箱：Agent 默认对命令和文件修改请求审批；可配置权限模式与工具白名单；企业需审查代码搜索范围与凭据访问。（D01-new-027）
- **事实 9：** 补充能力与网络调试映射：强调代码库级检索与线程协作，支持共享 thread 供团队查看推理与 diff；适合大型 monorepo 与跨仓理解任务。；本页角度 MCP 工具权限与数据外发，场景 MQTT 3.1.1/5 over TLS 联网与重连（D01-new-027）
- **事实 10：** 官方来源：Amp 文档 https://ampcode.com/manual；核验日期 2026-12-16（D01-new-027）

## 对象拆解与边界：Sourcegraph Amp 事实卡…（D01-new-027）

对「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」而言（D01-new-027），最省时间的顺序是先核对明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按 MCP 工具权限与数据外发执行并保留 `npm i -g @sourcegraph/amp` 的原始输出。（记录 S3628-7117/1） 若日志或抓包与预期不符，先复核固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 与版本信息，再调整假设（D01-new-027）。（记录 S3628-7117/2）

围绕 D01-new-027，计费事实：Amp Free 档有限额度；Amp Ads 或付费档按用量/订阅计费（Lite/Pro 等，以官网为准），企业可谈定制合同。（D01-new-027）；该条对应记录编号 S3628-7117。具体到 D01-new-027：数据条款：代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离、留存与训练豁免，需核对隐私条款。（D01-new-027）。对 D01-new-027 的验收而言，平台与模型：CLI（macOS/Linux）与 VS Code 扩展；支持多模型路由；企业可与 Sourcegraph 代码搜索集成。（D01-new-027）；核对通过后登记 S3628-7117。

把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：命令示例：`npm i -g @sourcegraph/amp；amp "任务"；amp --thread 继续会话；在 VS Code 中打开 Amp 侧栏；amp usage 查看用量。`（D01-new-027），最终以 `npm i -g @sourcegraph/amp` 输出复核（D01-new-027 / S3628-7117）。在执行记录中补充：补充能力与网络调试映射：强调代码库级检索与线程协作，支持共享 thread 供团队查看推理与 diff；适合大型 monorepo 与跨仓理解任务。；本页角度 MCP 工具权限与数据外发，场景 MQTT 3.1.1/5 over TLS 联网与重连（D01-new-027），并由 D01-new-027 的验收清单核对（S3628-7117）。示例值核对行（D01-new-027 / S3628-7117）：36 B、CRC16=0x986C、-93 dBm、退避 8 s、token 1148/388、费用 USD 0.00081（补充：见「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」）。

风险前置检查：Agent 默认对命令和文件修改请求审批；可配置权限模式与工具白名单；企业需审查代码搜索范围与凭据访问。；同时避免代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离、留存与训练豁免，需核对隐私条款。两项都要写成失败注入或回归用例（补充：见「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」）。（记录 S3628-7117/3） 本页算例/预算口径：种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3628-7117/4）

在 D01-new-027 的核查（编号 S3628-7117）中，明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填。面向 MQTT 3.1.1/5 over TLS 联网与重连，keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1；若偏差超阈值，按 D01-new-027 的步骤回退（S3628-7117）。把以下内容写入 D01-new-027 的复现记录：典型故障现象：CONNACK 0x05 not authorized（S3628-7117）。示例值核对行（D01-new-027 / S3628-7117）：36 B、CRC16=0x986C、-93 dBm、退避 8 s、token 1148/388、费用 USD 0.00081（补充：见「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」）。

面向 MQTT 3.1.1/5 over TLS 联网与重连的「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」（D01-new-027）：先列 MCP 工具权限与数据外发的输入/输出与判定阈值，再运行 `npm i -g @sourcegraph/amp` 对照结果。（记录 S3628-7117/5） 示例值核对行（D01-new-027 / S3628-7117）：36 B、CRC16=0x986C、-93 dBm、退避 8 s、token 1148/388、费用 USD 0.00081。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 MQTT 3.1.1/5 over TLS 联网与重连故障先读本页清单避免重复踩坑（补充：见「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」）。（记录 S3628-7117/6）

对 D01-new-027 而言，典型故障现象：每 90 s 断线重连，这是后续判定与回归的依据（S3628-7117）。面向 MQTT 3.1.1/5 over TLS 联网与重连，日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；若偏差超阈值，按 D01-new-027 的步骤回退（S3628-7117）。工作底稿里应保留这一条：Agent 默认对命令和文件修改请求审批；可配置权限模式与工具白名单；企业需审查代码搜索范围与凭据访问（D01-new-027 / S3628-7117）。

## 交付要点（8 条）（D01-new-027）

1. **范围与完成定义。** 处理「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」时先固定完成定义：以 `npm i -g @sourcegraph/amp` 复跑并满足「核验 Sourcegraph Amp 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Sourcegraph Amp（MQTT 3.1.1/5 over TLS 联网与重连场景），不顺手修改无关模块。记录 D01-new-027：对象 Sourcegraph Amp（MQTT 3.1.1/5 over TLS 联网与重连场景），方法 MCP 工具权限与数据外发，验收命令 `npm i -g @sourcegraph/amp`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Amp 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-27-mcp-perm，来源锚点 Amp 文档，算例/预算种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081） 仅用于说明计算口径。核验口径 D01-new-027：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-new-027：先执行 `npm i -g @sourcegraph/amp` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Sourcegraph Amp 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `npm i -g @sourcegraph/amp` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-new-027）：核验 Sourcegraph Amp 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-new-027）：Agent 默认对命令和文件修改请求审批；可配置权限模式与工具白名单；企业需审查代码搜索范围与凭据访问。；次级风险代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离、留存与训练豁免，需核对隐私条款。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-new-027）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-new-027）：下次重跑 `npm i -g @sourcegraph/amp`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D01-new-027）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-027）（补充：见「Sourcegraph Amp 事实卡：MCP 工具权限与数据外发的价格、许可、权限与限制」）。

```bash
npm i -g @sourcegraph/amp
amp "任务"
amp --thread 继续会话
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
# 证据保存与校验：种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081）
sha256sum evidence_D01-new-027.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-027）

```json
{
  "tool": "Sourcegraph Amp",
  "version": "2026-12 当前版本",
  "aspect": "MCP 工具权限与数据外发",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 默认对命令和文件修改请求审批；可配置权限模式与工具白名单；企业需审查代码搜索范围与凭据访问。",
  "data_terms": "代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离、留存与训练豁免，需核对隐私条款。",
  "limit": "专注于代码库搜索与大仓库上下文；Agent 可跨文件检索、编辑并运行命令，窗口随模型变化，支持线程共享。"
}
```

## 核对、判定与证据矩阵（D01-new-027）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Sourcegraph Amp 事实卡：MCP…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「Sourcegraph Amp 事实卡：MCP…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「Sourcegraph Amp 事实卡：MCP…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「Sourcegraph Amp 事实卡：MCP…」核对：核验 Sourcegraph Amp 官方价格/版本/许可/数据条款… | 是否满足「核验 Sourcegraph Amp 官方价格/版本/许可/数据条款（2026-12-16… | 命令 `npm i -g @sourcegraph/amp` 输出/日志 | 通过 / 需复核（D01-new-027） |
| 检查维度 5 | 「Sourcegraph Amp 事实卡：MCP…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `npm i -g @sourcegraph/amp` 输出/日志 | 通过 / 需复核（D01-new-027） |

## 资源与成本口径（D01-new-027）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1148 token / 输出约 388 token | 按示例单价折算 USD 0.00081；种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -93 dBm，帧长 36 B，CRC16=0x986C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-027 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D01-new-027）

- **误区 1：** 把「Agent 默认对命令和文件修改请求审批；可配置权限模式与工具白名单；企业需审查代码搜索范围与凭据访问。」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-027）。纠正：代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离、留存与训练豁免，需核对隐私条款。（记录 D01-new-027）。
- **误区 2：** 未核对版本与来源就引用参数：Amp 文档的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D01-new-027）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D01-new-027）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离…，必须保留失败输出与 diff（D01-new-027）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-027）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3628 示例：帧长 36 B、CRC16=0x986C、RSSI -93 dBm、退避 8 s、输入约 1148 token/输出约 388 token（示例单价折算 USD 0.00081） 仅作口径说明，上板需仪器与环境记录（D01-new-027）。纠正：Agent 默认对命令和文件修改请求审批；可配置权限模式与工具白名单；企业需审查代码搜索范围与凭据访问。（记录 D01-new-027）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-027）。纠正：代码与对话发往 Sourcegraph 服务或配置的模型；企业版可谈数据隔离、留存与训练豁免，需核对隐私条款。（记录 D01-new-027）。

## 验收检查清单（D01-new-027）

- [ ] 核验 Sourcegraph Amp 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-027）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-027）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-027）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-027）
- [ ] 命令可复制复跑并记录退出码（D01-new-027）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-027）
- [ ] 已保存 `npm i -g @sourcegraph/amp` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-027）
- [ ] 已核对 Amp 文档的适用版本/章节并标注来源（D01-new-027）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-027）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-027）

## 参考与互链（D01-new-027）

- 同模块关联：[r05-022-tool-22-weaknet-stress.md](r05-022-tool-22-weaknet-stress.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-new-027）

以下来源用于「Sourcegraph Amp 事实卡：MCP…」 口径核对（记录 D01-new-027），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Amp 文档：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-027）
- Sourcegraph：[https://sourcegraph.com/](https://sourcegraph.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-027）
- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-027）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-027）

---

**上一篇**：[Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包/串口命令审批与沙箱要点](./r05-026-tool-26-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Augment Code 模型路由、上下文窗口与长日志核对表：版本、命令与数据边界](./r05-028-tool-28-routing-context.md)
