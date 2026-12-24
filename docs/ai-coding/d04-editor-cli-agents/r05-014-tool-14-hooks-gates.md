---
title: "在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁与失败阻断"
description: "围绕 opencode 的Hooks 门禁与失败阻断：在提交/保存/工具调用前后挂接 hooks，拦截密钥泄露、抓包明文凭据、未脱敏日志与越界文件，结合 CoAP 与 Thread/Matter 入网调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁与失败阻断

「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁与失败阻断」不假设读者已记住手册细节，因此把对象「opencode（CoAP 与 Thread/Matter 入网场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-014）。本页按 Hooks 门禁与失败阻断组织：验收命令为 `opencode`，通过标准为「核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735）。

## 工程锚点表：在CoAP 与 Thread…（D04-new-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（CoAP 与 Thread/Matter 入网场景） · 记录 D04-new-014 |
| 主题焦点 | 围绕 opencode 的Hooks 门禁与失败阻断：在提交/保存/工具调用前后挂接 hooks，拦截密钥泄露、抓包明文凭据、未脱敏日志与越界文件，结合 CoAP 与 Thread/Matter 入网调试给出命令… · 记录 D04-new-014 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D04-new-014 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D04-new-014 |
| 主验证命令 | `opencode` · 记录 D04-new-014 |
| 验收指标 | 核验 opencode 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-014 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D04-new-014 |

## 硬件/网络参数速查：在CoAP 与 Thread/Matter…（D04-new-014）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D04-new-014） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-014 的版本、链接与复查周期 |

## 可核验事实清单（D04-new-014）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-new-014）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费。（D04-new-014）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。（D04-new-014）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（D04-new-014）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。（D04-new-014）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型。（D04-new-014）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider、permission 与…`（D04-new-014）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。（D04-new-014）
- **事实 9：** 补充能力与网络调试映射：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则。；本页角度 Hooks 门禁与失败阻断，场景 CoAP 与 Thread/Matter 入网（D04-new-014）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-new-014）

## 工程场景与边界条件：在CoAP 与 Thread…（D04-new-014）

本页 D04-new-014 处理「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks…」，对象锁定为 opencode（CoAP 与 Thread/Matter 入网场景），方法以 Hooks 门禁与失败阻断为主线，先固定种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735）。（记录 S5394-4156/1） 如果 opencode 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S5394-4156/2）

工作底稿里应保留这一条：工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-new-014）（D04-new-014 / S5394-4156）。把以下内容写入 D04-new-014 的复现记录：许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。（D04-new-014）（S5394-4156）。现场核对项（D04-new-014）：上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。（D04-new-014），同时保留 S5394-4156 的原始输出。

从风险控制角度，平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型。（D04-new-014）；在 D04-new-014 中把它写成失败注入或回归用例（S5394-4156）（补充：见「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁与失败阻断」）。从风险控制角度，权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。（D04-new-014）；在 D04-new-014 中把它写成失败注入或回归用例（S5394-4156）（补充：见「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁与失败阻断」）。本页 S5394-4156 复算样例：0x1372（CRC16）、122 B 载荷、-44 dBm、16 s、1514/234 token、USD 0.000735，记录于 D04-new-014。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁与失败阻断」）。（记录 S5394-4156/3） 本页 D04-new-014 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S5394-4156/4）

记录 D04-new-014 的关键前提：官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-new-014）；对应 S5394-4156 的证据文件。在 CoAP 与 Thread/Matter 入网任务里，CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26，随后用 D04-new-014/S5394-4156 的记录对照预期。复核清单第 D04-new-014 项：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端（编号 S5394-4156）。编号 S5394-4156（D04-new-014）的算例条件：CRC16=0x1372，帧长 122 B，信号 -44 dBm，重试退避 16 s，预算 1514+234 token（USD 0.000735）。

「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks…」是 D04-new-014 的核心记录：对象 opencode（CoAP 与 Thread/Matter 入网场景），方法 Hooks 门禁与失败阻断，所有数值均标注来源/测试条件，种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735）。（记录 S5394-4156/5） 对 D04-new-014 的预算口径（S5394-4156）：输入 1514 token、输出 234 token、折算 USD 0.000735；伴随 0x1372/122 B/-44 dBm/16 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 CoAP 与 Thread/Matter 入网故障先读本页清单避免重复踩坑（补充：见「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁与失败阻断」）。（记录 S5394-4156/6）

在 D04-new-014 的证据表中补一行：典型故障现象：CoAP 4.04 或超时无响应（编号 S5394-4156）。在执行记录中补充：日志样例：I (2330) openthread: State: detached -> child，并由 D04-new-014 的验收清单核对（S5394-4156）。本页证据要求写明：日志样例：W (8000) coap: retransmission #4 timeout，并据此记录 S5394-4156。

## 关键结论与口径（8 条）（D04-new-014）

1. **范围与完成定义。** 处理「在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks…」时先固定完成定义：以 `opencode` 复跑并满足「核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 opencode（CoAP 与 Thread/Matter 入网场景），不顺手修改无关模块。记录 D04-new-014：对象 opencode（CoAP 与 Thread/Matter 入网场景），方法 Hooks 门禁与失败阻断，验收命令 `opencode`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-14-hooks-gates，来源锚点 opencode 文档，算例/预算种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D04-new-014：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `opencode` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D04-new-014：先执行 `opencode` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D04-new-014）：核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D04-new-014）：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D04-new-014）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-014）：下次重跑 `opencode`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D04-new-014）

以下命令按 CoAP 与 Thread/Matter 入网与 Hooks 门禁与失败阻断的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-014）。

```bash
opencode
opencode run "任务"
opencode auth login
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
# 证据保存与校验：种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735）
sha256sum evidence_D04-new-014.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-014）

```json
{
  "tool": "opencode",
  "version": "2026-12 当前稳定版",
  "aspect": "Hooks 门禁与失败阻断",
  "price_reviewed_at": "2026-12-16",
  "permission": "permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent…",
  "data_terms": "会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。",
  "limit": "支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。"
}
```

## 检查维度对照（D04-new-014）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「在CoAP 与 Thread/Matter…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「在CoAP 与 Thread/Matter…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「在CoAP 与 Thread/Matter…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「在CoAP 与 Thread/Matter…」核对：核验 opencode 官方价格/版本/许可/数据条款… | 是否满足「核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `opencode` 输出/日志 | 通过 / 需复核（D04-new-014） |
| 检查维度 5 | 「在CoAP 与 Thread/Matter…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `opencode` 输出/日志 | 通过 / 需复核（D04-new-014） |

## 预算与权限边界表（D04-new-014）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1514 token / 输出约 234 token | 按示例单价折算 USD 0.000735；种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -44 dBm，帧长 122 B，CRC16=0x1372 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-014 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D04-new-014）

- **误区 1：** 把「permission 可按 edit/bash/webfetch 设 ask/allow/deny…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-014）。纠正：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（记录 D04-new-014）。
- **误区 2：** 未核对版本与来源就引用参数：opencode 文档的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D04-new-014）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D04-new-014）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存…，必须保留失败输出与 diff（D04-new-014）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-014）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5394 示例：帧长 122 B、CRC16=0x1372、RSSI -44 dBm、退避 16 s、输入约 1514 token/输出约 234 token（示例单价折算 USD 0.000735） 仅作口径说明，上板需仪器与环境记录（D04-new-014）。纠正：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…（记录 D04-new-014）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-014）。纠正：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（记录 D04-new-014）。

## 验收核对表（D04-new-014）

- [ ] 核验 opencode 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-014）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-014）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-014）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-014）
- [ ] 命令可复制复跑并记录退出码（D04-new-014）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-014）
- [ ] 已保存 `opencode` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-014）
- [ ] 已核对 opencode 文档的适用版本/章节并标注来源（D04-new-014）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-014）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-014）

## 相关条目（D04-new-014）

- 配套深化页：[r05-deepen-014-tool-14-hooks-gates-automation.md](r05-deepen-014-tool-14-hooks-gates-automation.md)
- 同模块关联：[r05-015-tool-15-team-cost-exit.md](r05-015-tool-15-team-cost-exit.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与核验日期（D04-new-014）

以下来源用于「在CoAP 与 Thread/Matter 入网调试中核验…」 口径核对（记录 D04-new-014），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）
- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-014）

---

**上一篇**：[Continue 配置实录：非交互批量与多文件补丁（BLE GATT）](./r05-013-tool-13-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TC](./r05-015-tool-15-team-cost-exit.md)
