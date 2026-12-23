---
title: "深化：dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/协议调试边界）——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕 dsh (DeepSeek Harness) 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 MQTT 3.1.1/5 over TLS 联网与重连调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-015-tool-15-mcp-perm.md"
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/协议调试边界）——审计证据、合规与许可

「深化：dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/协议调试边界）——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「dsh (DeepSeek Harness)（MQTT 3.1.1/5 over TLS 联网与重连场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-015）。本页按审计证据、合规与许可组织：验收命令为 `npm i -g @deepseek-ai/dsh（包名以官方为准）`，通过标准为「核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2477 示例：帧长 85 B、CRC16=0x759D、RSSI -42 dBm、退避 4 s、输入约 1397 token/输出约 197 token（示例单价折算 USD 0.000655）。

## 本页信息卡：深化：dsh (DeepSeek…（D01-deepen-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（MQTT 3.1.1/5 over TLS 联网与重连场景） · 记录 D01-deepen-015 |
| 主题焦点 | 审计证据、合规与许可：围绕 dsh (DeepSeek Harness) 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 MQTT 3.1.1/5 over TLS 联网与重连调试 · 记录 D01-deepen-015 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D01-deepen-015 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D01-deepen-015 |
| 主验证命令 | `npm i -g @deepseek-ai/dsh（包名以官方为准）` · 记录 D01-deepen-015 |
| 验收指标 | 核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-015 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D01-deepen-015 |

## 寄存器与命令速查：深化：dsh (DeepSeek…（D01-deepen-015）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D01-deepen-015） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2477 示例：帧长 85 B、CRC16=0x759D、RSSI -42 dBm、退避 4 s、输入约 1397 token/输出约 197 token（示例单价折算 USD 0.000655） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-015 的版本、链接与复查周期 |

## 数据与来源事实（D01-deepen-015）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D01-deepen-015）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准。（D01-deepen-015）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。（D01-deepen-015）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型。（D01-deepen-015）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环。（D01-deepen-015）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具。（D01-deepen-015）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version。`（D01-deepen-015）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。（D01-deepen-015）
- **事实 9：** 补充能力与网络调试映射：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据。；本页角度审计证据、合规与许可，场景 MQTT 3.1.1/5 over TLS 联网与重连（D01-deepen-015）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D01-deepen-015）

## 场景说明与限制条件：深化：dsh (DeepSeek…（D01-deepen-015）

把「深化：dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络…」当作一次可复跑的小工程（D01-deepen-015）：对象 dsh (DeepSeek Harness)（MQTT 3.1.1/5 over TLS 联网与重连场景），关键约束明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，并用审计证据、合规与许可固定变量。（记录 S2477-8925/1） 执行顺序采用单变量：先记录基线 `npm i -g @deepseek-ai/dsh（包名以官方为准）`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S2477-8925/2）

检查 D01-deepen-015 时不要漏掉：核对官方文档、版本与价格/许可字段；把它对应到编号 S2477-8925 的命令输出。记录 D01-deepen-015 的关键前提：用网络调试任务验证命令与输出；对应 S2477-8925 的证据文件。把以下内容写入 D01-deepen-015 的复现记录：计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准。（D01-deepen-015）（S2477-8925）。

针对审计证据、合规与许可的落地：许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。（D01-deepen-015）；把 D01-deepen-015 的判定结果写入 S2477-8925。另一条可核验信息：上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环。（D01-deepen-015）；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D01-deepen-015 / S2477-8925）（补充：见「深化：dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/协议调试边界）——审计证据、合规与许可」）。示例值核对行（D01-deepen-015 / S2477-8925）：85 B、CRC16=0x759D、-42 dBm、退避 4 s、token 1397/197、费用 USD 0.000655。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/协议调试边界）——审计证据、合规与许可」）。（记录 S2477-8925/3） 验收以「核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S2477-8925/4）

围绕 D01-deepen-015，命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version。`（D01-deepen-015）；该条对应记录编号 S2477-8925。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，补充能力与网络调试映射：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据。；本页角度审计证据、合规与许可，场景 MQTT 3.1.1/5 over TLS 联网与重连（D01-deepen-015）；在 D01-deepen-015 中以 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 复验并登记 S2477-8925。围绕 D01-deepen-015，明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填；该条对应记录编号 S2477-8925。记录 D01-deepen-015/S2477-8925 的示例参数：85 B 帧、0x759D 校验、-42 dBm、4 s 退避、1397/197 token（USD 0.000655）。

本页 D01-deepen-015 的讨论边界限定在 dsh (DeepSeek Harness)（MQTT 3.1.1/5 over TLS 联网与重连场景）：不做无关 refactor，只围绕审计证据、合规与许可收集可验证证据，种子 2477 示例：帧长 85 B、CRC16=0x759D、RSSI -42 dBm、退避 4 s、输入约 1397 token/输出约 197 token（示例单价折算 USD 0.000655）。（记录 S2477-8925/5） 示例值核对行（D01-deepen-015 / S2477-8925）：85 B、CRC16=0x759D、-42 dBm、退避 4 s、token 1397/197、费用 USD 0.000655。记录 D01-deepen-015 的下一步：按 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 复跑并保存输出；若仍失败，把按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… 写成最小反例。（记录 S2477-8925/6）

现场核对项（D01-deepen-015）：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1，同时保留 S2477-8925 的原始输出。在执行记录中补充：典型故障现象：CONNACK 0x05 not authorized，并由 D01-deepen-015 的验收清单核对（S2477-8925）。检查 D01-deepen-015 时不要漏掉：典型故障现象：每 90 s 断线重连；把它对应到编号 S2477-8925 的命令输出。

## 关键结论与口径（8 条）（D01-deepen-015）

1. **范围与完成定义。** 「深化：dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络…」的第一约束是边界：对象 dsh (DeepSeek Harness)（MQTT 3.1.1/5 over TLS 联网与重连场景），方法审计证据、合规与许可，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-deepen-015：对象 dsh (DeepSeek Harness)（MQTT 3.1.1/5 over TLS 联网与重连场景），方法审计证据、合规与许可，验收命令 `npm i -g @deepseek-ai/dsh（包名以官方为准）`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-15-mcp-perm-audit-license，来源锚点 DeepSeek 开放平台文档，算例/预算种子 2477 示例：帧长 85 B、CRC16=0x759D、RSSI -42 dBm、退避 4 s、输入约 1397 token/输出约 197 token（示例单价折算 USD 0.000655）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-deepen-015：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-deepen-015：先执行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-deepen-015）：核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；次级风险：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…。两者都应写成反例/失败注入并加入回归集。反例记录（D01-deepen-015）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-deepen-015）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-deepen-015）：下次重跑 `npm i -g @deepseek-ai/dsh（包名以官方为准）`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-deepen-015）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-015）（补充：见「深化：dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/协议调试边界）——审计证据、合规与许可」）。

```bash
npm i -g @deepseek-ai/dsh（包名以官方为准）
dsh tui
dsh web
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
tcpdump -i any -nn -s0 -w mqtt.pcap 'port 8883'
# 证据保存与校验：种子 2477 示例：帧长 85 B、CRC16=0x759D、RSSI -42 dBm、退避 4 s、输入约 1397 token/输出约 197 token（示例单价折算 USD 0.000655）
sha256sum evidence_D01-deepen-015.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-015）

```json
{
  "tool": "dsh (DeepSeek Harness)",
  "version": "2026-12 当前版本",
  "aspect": "审计证据、合规与许可",
  "price_reviewed_at": "2026-12-16",
  "permission": "按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。",
  "data_terms": "DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型…",
  "limit": "上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环。"
}
```

## 证据与判定表（D01-deepen-015）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：dsh (DeepSeek Harness)…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：dsh (DeepSeek Harness)…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：dsh (DeepSeek Harness)…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：dsh (DeepSeek Harness)…」核对：核验 dsh (DeepSeek Harness) 官方价格/版本… | 是否满足「核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款…」 | 命令 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 输出/日志 | 通过 / 需复核（D01-deepen-015） |
| 检查维度 5 | 「深化：dsh (DeepSeek Harness)…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 输出/日志 | 通过 / 需复核（D01-deepen-015） |

## 预算、重试与时间口径（D01-deepen-015）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1397 token / 输出约 197 token | 按示例单价折算 USD 0.000655；种子 2477 示例：帧长 85 B、CRC16=0x759D、RSSI -42 dBm、退避 4 s、输入约 1397 token/输出约 197 token（示例单价折算 USD 0.000655） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -42 dBm，帧长 85 B，CRC16=0x759D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-015 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D01-deepen-015）

- **误区 1：** 把「按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-015）。纠正：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…（记录 D01-deepen-015）。
- **误区 2：** 未核对版本与来源就引用参数：DeepSeek 开放平台文档的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D01-deepen-015）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D01-deepen-015）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 DeepSeek API 的数据处理按 DeepSeek…，必须保留失败输出与 diff（D01-deepen-015）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-015）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2477 示例：帧长 85 B、CRC16=0x759D、RSSI -42 dBm、退避 4 s、输入约 1397 token/输出约 197 token（示例单价折算 USD 0.000655） 仅作口径说明，上板需仪器与环境记录（D01-deepen-015）。纠正：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…（记录 D01-deepen-015）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-015）。纠正：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…（记录 D01-deepen-015）。

## 交付前自查（D01-deepen-015）

- [ ] 核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-015）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-015）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-015）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-015）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-015）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-015）
- [ ] 已保存 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-015）
- [ ] 已核对 DeepSeek 开放平台文档的适用版本/章节并标注来源（D01-deepen-015）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-015）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-015）

## 相关页面（D01-deepen-015）

- 基础页：[r05-015-tool-15-mcp-perm.md](r05-015-tool-15-mcp-perm.md)
- 同模块关联：[r05-deepen-009-tool-09-failure-postmortem-handoff.md](r05-deepen-009-tool-09-failure-postmortem-handoff.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-deepen-015）

以下来源用于「深化：dsh (DeepSeek Harness) 事实卡…」 口径核对（记录 D01-deepen-015），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）
- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）

---

**上一篇**：[opencode 抓包/串口命令审批与沙箱核对表：版本、命令与数据边界——团队席位、成本与](./r05-deepen-014-tool-14-capture-perm-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收——版本升级](./r05-deepen-016-tool-16-routing-context-upgrade-regression.md)
