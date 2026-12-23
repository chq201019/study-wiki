---
title: "Emacs AI（gptel / Aidermacs） 团队策略、成本与退出迁移拆分与验收：BLE GATT案例"
description: "围绕 Emacs AI（gptel / Aidermacs） 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合 BLE GATT/GAP 连接与通知调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "gptel · https://github.com/karthink/gptel · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aidermacs · https://github.com/MatthewZMD/aidermacs · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Emacs AI（gptel / Aidermacs） 团队策略、成本与退出迁移拆分与验收：BLE GATT案例

「Emacs AI（gptel / Aidermacs） 团队策略、成本与退出迁移拆分与验收：BLE GATT案例」不假设读者已记住手册细节，因此把对象「Emacs AI（gptel / Aidermacs）（BLE GATT/GAP 连接与通知场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-025）。本页按团队策略、成本与退出迁移组织：验收命令为 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀`，通过标准为「核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763）。

## 对象、参数与验收锚点：Emacs AI（gptel /…（D04-new-025）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Emacs AI（gptel / Aidermacs）（BLE GATT/GAP 连接与通知场景） · 记录 D04-new-025 |
| 主题焦点 | 围绕 Emacs AI（gptel / Aidermacs） 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合 BLE GATT/GAP 连接与通知调试给出命令… · 记录 D04-new-025 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D04-new-025 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D04-new-025 |
| 主验证命令 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` · 记录 D04-new-025 |
| 验收指标 | 核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-025 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D04-new-025 |

## 硬件/网络参数速查：Emacs AI（gptel /…（D04-new-025）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D04-new-025） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-025 的版本、链接与复查周期 |

## 核验事实列表（D04-new-025）

- **事实 1：** 工具身份：Emacs AI（gptel / Aidermacs） 属于Emacs 编辑器 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前版本（D04-new-025）
- **事实 2：** 计费事实：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。（D04-new-025）
- **事实 3：** 许可事实：GPL 生态开源插件；模型服务另有条款。（D04-new-025）
- **事实 4：** 数据条款：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider 隐私条款。（D04-new-025）
- **事实 5：** 上下文限制：上下文来自当前 buffer、region、org-mode 与显式附加文件；用户需手动控制缓冲大小与 token 预算。（D04-new-025）
- **事实 6：** 平台与模型：GNU Emacs 27+（随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、Kagi、OpenRouter 等后端。（D04-new-025）
- **事实 7：** 命令示例：`gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x aidermacs-transient-menu。`（D04-new-025）
- **事实 8：** 权限与沙箱：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。（D04-new-025）
- **事实 9：** 补充能力与网络调试映射：gptel 支持 org 工具调用与 tool-use；Aidermacs 模仿 Aider 的 /add、/architect、git commit 流程，适合 Emacs 原生工作流。；本页角度团队策略、成本与退出迁移，场景 BLE GATT/GAP 连接与通知（D04-new-025）
- **事实 10：** 官方来源：gptel https://github.com/karthink/gptel；核验日期 2026-12-16（D04-new-025）

## 对象拆解与边界：Emacs AI（gptel /…（D04-new-025）

页面 D04-new-025 以 Emacs AI（gptel / Aidermacs）（BLE GATT/GAP 连接与通知场景） 为中心，不做范围外改动；主线团队策略、成本与退出迁移，种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763）。（记录 S6461-7591/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 gptel 的版本与访问日期。（记录 S6461-7591/2）

对 D04-new-025 而言，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流，这是后续判定与回归的依据（S6461-7591）。将典型故障现象：写特征返回 ATT 0x0D 列为 D04-new-025 的必填证据（编号 S6461-7591）。在 D04-new-025 的核查（编号 S6461-7591）中，日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms。

从 BLE GATT/GAP 连接与通知的观测点出发，日志样例：W (15320) bt: supervision timeout, reason=0x08；D04-new-025 的复跑结果记入 S6461-7591。把上述事实落到 BLE GATT/GAP 连接与通知场景：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…，最终以 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 输出复核（D04-new-025 / S6461-7591）。本页 D04-new-025 的种子算例（S6461-7591）：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（USD 0.000763）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「Emacs AI（gptel / Aidermacs） 团队策略、成本与退出迁移拆分与验收：BLE GATT案例」）。（记录 S6461-7591/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 BLE GATT/GAP 连接与通知故障先读本页清单避免重复踩坑。（记录 S6461-7591/4）

围绕 D04-new-025，连接参数与手机策略不兼容导致监督超时；该条对应记录编号 S6461-7591。从风险控制角度，核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）；在 D04-new-025 中把它写成失败注入或回归用例（S6461-7591）。将只读/写操作权限分级并测试拒绝越界列为 D04-new-025 的必填证据（编号 S6461-7591）。示例值核对行（D04-new-025 / S6461-7591）：109 B、CRC16=0x482D、-66 dBm、退避 2 s、token 1181/341、费用 USD 0.000763。

面向 BLE GATT/GAP 连接与通知的「Emacs AI（gptel / Aidermacs） 团队策略、成本与退出迁移拆分与验收：BLE…」（D04-new-025）：先列团队策略、成本与退出迁移的输入/输出与判定阈值，再运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 对照结果。（记录 S6461-7591/5） 记录 D04-new-025/S6461-7591 的示例参数：109 B 帧、0x482D 校验、-66 dBm、2 s 退避、1181/341 token（USD 0.000763）。完成后把本页 D04-new-025 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6461-7591/6）

复核 D04-new-025 时逐字确认：核对官方文档、版本与价格/许可字段（S6461-7591）。把上述事实落到 BLE GATT/GAP 连接与通知场景：用网络调试任务验证命令与输出，最终以 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 输出复核（D04-new-025 / S6461-7591）。现场核对项（D04-new-025）：计费事实：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。（D04-new-025），同时保留 S6461-7591 的原始输出。

## 操作要点（8 条）（D04-new-025）

1. **范围与完成定义。** 「Emacs AI（gptel / Aidermacs） 团队策略、成本与退出迁移拆分与验收：BLE…」的第一约束是边界：对象 Emacs AI（gptel / Aidermacs）（BLE GATT/GAP 连接与通知场景），方法团队策略、成本与退出迁移，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-025：对象 Emacs AI（gptel / Aidermacs）（BLE GATT/GAP 连接与通知场景），方法团队策略、成本与退出迁移，验收命令 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀`。
2. **输入证据与上下文。** 把 gptel 的适用版本、章节与本地 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-25-team-cost-exit，来源锚点 gptel，算例/预算种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763） 仅用于说明计算口径。核验口径 D04-new-025：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-new-025：先执行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-025）：核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…；次级风险：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线…。两者都应写成反例/失败注入并加入回归集。反例记录（D04-new-025）：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…；次级风险请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763） 记录。边界记录（D04-new-025）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-025）：下次重跑 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D04-new-025）

以下命令按 BLE GATT/GAP 连接与通知与团队策略、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-025）。

```bash
gptel：C-c RET 发送、C-u C-c RET 带上下文前缀
M-x gptel-menu
Aidermacs：M-x aidermacs-transient-menu。
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
# 证据保存与校验：种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763）
sha256sum evidence_D04-new-025.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-025）

```json
{
  "tool": "Emacs AI（gptel / Aidermacs）",
  "version": "2026-12 社区当前版本",
  "aspect": "团队策略、成本与退出迁移",
  "price_reviewed_at": "2026-12-16",
  "permission": "编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。",
  "data_terms": "请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider 隐私条款。",
  "limit": "上下文来自当前 buffer、region、org-mode 与显式附加文件；用户需手动控制缓冲大小与 token 预算。"
}
```

## 风险与证据矩阵（D04-new-025）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Emacs AI（gptel / Aidermacs…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「Emacs AI（gptel / Aidermacs…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「Emacs AI（gptel / Aidermacs…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「Emacs AI（gptel / Aidermacs…」核对：核验 Emacs AI（gptel / Aidermacs）… | 是否满足「核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可… | 命令 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 输出/日志 | 通过 / 需复核（D04-new-025） |
| 检查维度 5 | 「Emacs AI（gptel / Aidermacs…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 输出/日志 | 通过 / 需复核（D04-new-025） |

## token/重试预算表（D04-new-025）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1181 token / 输出约 341 token | 按示例单价折算 USD 0.000763；种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 109 B，CRC16=0x482D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-025 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D04-new-025）

- **误区 1：** 把「编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-025）。纠正：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按…（记录 D04-new-025）。
- **误区 2：** 未核对版本与来源就引用参数：gptel 的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D04-new-025）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D04-new-025）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama…，必须保留失败输出与 diff（D04-new-025）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-025）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6461 示例：帧长 109 B、CRC16=0x482D、RSSI -66 dBm、退避 2 s、输入约 1181 token/输出约 341 token（示例单价折算 USD 0.000763） 仅作口径说明，上板需仪器与环境记录（D04-new-025）。纠正：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…（记录 D04-new-025）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-025）。纠正：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按…（记录 D04-new-025）。

## 验收检查清单（D04-new-025）

- [ ] 核验 Emacs AI（gptel / Aidermacs） 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-025）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-025）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-025）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-025）
- [ ] 命令可复制复跑并记录退出码（D04-new-025）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-025）
- [ ] 已保存 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-025）
- [ ] 已核对 gptel 的适用版本/章节并标注来源（D04-new-025）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-025）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-025）

## 关联页面（D04-new-025）

- 同模块关联：[r05-023-tool-23-noninteractive-multifile.md](r05-023-tool-23-noninteractive-multifile.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-new-025）

以下来源用于「Emacs AI（gptel / Aidermacs） 团队策略…」 口径核对（记录 D04-new-025），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- gptel：[https://github.com/karthink/gptel](https://github.com/karthink/gptel)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）
- Aidermacs：[https://github.com/MatthewZMD/aidermacs](https://github.com/MatthewZMD/aidermacs)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-025）

---

**上一篇**：[在GNSS/NFC/ESP-NOW 外设联调调试中核验 Neovim AI 插件（avante.](./r05-024-tool-24-hooks-gates.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地——弱](./r05-deepen-001-tool-01-config-rule-weaknet-stress.md)
