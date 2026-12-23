---
title: "深化：Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包/串口命令审批与沙箱要点——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕 Tabnine 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 BLE GATT/GAP 连接与通知调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-026-tool-26-capture-perm.md"
fact_card: true
sources:
  - "Tabnine 文档 · https://docs.tabnine.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Tabnine 定价 · https://www.tabnine.com/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包/串口命令审批与沙箱要点——团队席位、成本与退出迁移

「深化：Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包/串口命令审批与沙箱要点——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「Tabnine（BLE GATT/GAP 连接与通知场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-026）。本页按团队席位、成本与退出迁移组织：验收命令为 `安装对应 IDE 插件后登录或配置自托管 endpoint`，通过标准为「核验 Tabnine 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 3544 示例：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（示例单价折算 USD 0.000684）。

## 场景锚点与输入事实：深化：Tabnine 在 Wi-Fi…（D01-deepen-026）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Tabnine（BLE GATT/GAP 连接与通知场景） · 记录 D01-deepen-026 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕 Tabnine 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 BLE GATT/GAP 连接与通知调试 · 记录 D01-deepen-026 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D01-deepen-026 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D01-deepen-026 |
| 主验证命令 | `安装对应 IDE 插件后登录或配置自托管 endpoint` · 记录 D01-deepen-026 |
| 验收指标 | 核验 Tabnine 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-026 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D01-deepen-026 |

## 寄存器与命令速查：深化：Tabnine 在 Wi-Fi/BLE…（D01-deepen-026）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D01-deepen-026） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3544 示例：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（示例单价折算 USD 0.000684） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-026 的版本、链接与复查周期 |

## 可核验事实清单（D01-deepen-026）

- **事实 1：** 工具身份：Tabnine 属于代码补全与企业 AI 平台，厂商 Tabnine，适用版本 2026-12 当前版本（D01-deepen-026）
- **事实 2：** 计费事实：Dev 免费有限补全；Pro/Enterprise 按用户/月订阅，Enterprise 提供私有部署与定制模型报价；以官网为准。（D01-deepen-026）
- **事实 3：** 许可事实：专有商业软件；企业版支持自托管/私有云部署。（D01-deepen-026）
- **事实 4：** 数据条款：提供零留存与私有部署选项；训练数据政策按产品档位与企业协议，企业可禁用共享模型只用私有模型。（D01-deepen-026）
- **事实 5：** 上下文限制：补全基于当前文件与项目上下文；Chat 上下文受模型与企业索引配置限制，私有模型窗口按部署规格确定。（D01-deepen-026）
- **事实 6：** 平台与模型：VS Code、JetBrains、Visual Studio、Eclipse、Vim/Neovim、Emacs 等主流 IDE；支持自托管模型与 air-gapped 部署。（D01-deepen-026）
- **事实 7：** 命令示例：`安装对应 IDE 插件后登录或配置自托管 endpoint；设置中开启/关闭代码补全与 Chat；管理员用 Tabnine Hub 管理策略。`（D01-deepen-026）
- **事实 8：** 权限与沙箱：企业控制台可关闭代码片段上传、设定敏感文件排除、限制外部模型；本地补全默认在边界内运行，Chat 工具能力按产品版本。（D01-deepen-026）
- **事实 9：** 补充能力与网络调试映射：主打企业隐私与私有化部署，支持团队模型微调与代码库索引；适合合规要求高、不能使用公有云的团队。；本页角度团队席位、成本与退出迁移，场景 BLE GATT/GAP 连接与通知（D01-deepen-026）
- **事实 10：** 官方来源：Tabnine 文档 https://docs.tabnine.com/；核验日期 2026-12-16（D01-deepen-026）

## 问题背景与适用边界：深化：Tabnine 在 Wi-Fi…（D01-deepen-026）

本页 D01-deepen-026 的讨论边界限定在 Tabnine（BLE GATT/GAP 连接与通知场景）：不做无关 refactor，只围绕团队席位、成本与退出迁移收集可验证证据，种子 3544 示例：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（示例单价折算 USD 0.000684）。（记录 S3544-1119/1） 执行顺序采用单变量：先记录基线 `安装对应 IDE 插件后登录或配置自托管 endpoint`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S3544-1119/2）

现场核对项（D01-deepen-026）：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，同时保留 S3544-1119 的原始输出。复核 D01-deepen-026 时逐字确认：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）（S3544-1119）。将典型故障现象：连接后约 30 s 断开列为 D01-deepen-026 的必填证据（编号 S3544-1119）。

结合 BLE GATT/GAP 连接与通知的现场条件，典型故障现象：写特征返回 ATT 0x0D；在 D01-deepen-026 中以 `安装对应 IDE 插件后登录或配置自托管 endpoint` 复验并登记 S3544-1119。在执行记录中补充：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms，并由 D01-deepen-026 的验收清单核对（S3544-1119）。本页 S3544-1119 复算样例：0xAA58（CRC16）、72 B 载荷、-64 dBm、16 s、1064/304 token、USD 0.000684，记录于 D01-deepen-026。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包/串口命令审批与沙箱要点——团队席位、成本与退出迁移」）。（记录 S3544-1119/3） 完成后把本页 D01-deepen-026 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S3544-1119/4）

将日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024 列为 D01-deepen-026 的必填证据（编号 S3544-1119）。针对团队席位、成本与退出迁移的落地：提供零留存与私有部署选项；训练数据政策按产品档位与企业协议，企业可禁用共享模型只用私有模型；把 D01-deepen-026 的判定结果写入 S3544-1119。对 D01-deepen-026 而言，把工具默认权限当最小授权，未审查外发与记录，这是后续判定与回归的依据（S3544-1119）。本页 D01-deepen-026 的种子算例（S3544-1119）：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（USD 0.000684）。

对「深化：Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包…」而言（D01-deepen-026），最省时间的顺序是先核对 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按团队席位、成本与退出迁移执行并保留 `安装对应 IDE 插件后登录或配置自托管 endpoint` 的原始输出。（记录 S3544-1119/5） 对 D01-deepen-026 的预算口径（S3544-1119）：输入 1064 token、输出 304 token、折算 USD 0.000684；伴随 0xAA58/72 B/-64 dBm/16 s 的复算参数。遗留项须写清影响范围、临时绕过方式与到期复查日；D01-deepen-026 记录不得只留结论。（记录 S3544-1119/6）

复核 D01-deepen-026 时逐字确认：规则文件/配置与当前版本字段一致（S3544-1119）。面向 BLE GATT/GAP 连接与通知的交叉验证：抓包/日志输出脱敏且不含 token 或密码，与 S3544-1119 对应的日志/抓包时间窗一并归档（D01-deepen-026）。对 D01-deepen-026 的验收而言，按最小权限配置规则/沙箱并测试越界；核对通过后登记 S3544-1119。

## 关键结论与口径（8 条）（D01-deepen-026）

1. **范围与完成定义。** 「深化：Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包…」的第一约束是边界：对象 Tabnine（BLE GATT/GAP 连接与通知场景），方法团队席位、成本与退出迁移，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-deepen-026：对象 Tabnine（BLE GATT/GAP 连接与通知场景），方法团队席位、成本与退出迁移，验收命令 `安装对应 IDE 插件后登录或配置自托管 endpoint`。
2. **输入证据与上下文。** 把 Tabnine 文档的适用版本、章节与本地 `安装对应 IDE 插件后登录或配置自托管 endpoint` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-26-capture-perm-team-seat，来源锚点 Tabnine 文档，算例/预算种子 3544 示例：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（示例单价折算 USD 0.000684）。
3. **事实参数与口径。** 引用官方来源 Tabnine 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-deepen-026：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `安装对应 IDE 插件后登录或配置自托管 endpoint` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-deepen-026：先执行 `安装对应 IDE 插件后登录或配置自托管 endpoint` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Tabnine 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `安装对应 IDE 插件后登录或配置自托管 endpoint` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-deepen-026）：核验 Tabnine 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-deepen-026）：企业控制台可关闭代码片段上传、设定敏感文件排除、限制外部模型；本地补全默认在边界内运行，Chat 工具能力按产品版本…；次级风险提供零留存与私有部署选项；训练数据政策按产品档位与企业协议，企业可禁用共享模型只用私有模型。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D01-deepen-026）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-deepen-026）：下次重跑 `安装对应 IDE 插件后登录或配置自托管 endpoint`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-deepen-026）

以下命令按 BLE GATT/GAP 连接与通知与团队席位、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-026）（补充：见「深化：Tabnine 在 Wi-Fi/BLE/MQTT 项目中的抓包/串口命令审批与沙箱要点——团队席位、成本与退出迁移」）。

```bash
安装对应 IDE 插件后登录或配置自托管 endpoint
设置中开启/关闭代码补全与 Chat
管理员用 Tabnine Hub 管理策略。
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
# 证据保存与校验：种子 3544 示例：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（示例单价折算 USD 0.000684）
sha256sum evidence_D01-deepen-026.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-026）

```json
{
  "tool": "Tabnine",
  "version": "2026-12 当前版本",
  "aspect": "团队席位、成本与退出迁移",
  "price_reviewed_at": "2026-12-16",
  "permission": "企业控制台可关闭代码片段上传、设定敏感文件排除、限制外部模型；本地补全默认在边界内运行，Chat 工具能力按产品版本。",
  "data_terms": "提供零留存与私有部署选项；训练数据政策按产品档位与企业协议，企业可禁用共享模型只用私有模型。",
  "limit": "补全基于当前文件与项目上下文；Chat 上下文受模型与企业索引配置限制，私有模型窗口按部署规格确定。"
}
```

## 核对、判定与证据矩阵（D01-deepen-026）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Tabnine 在 Wi-Fi/BLE…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：Tabnine 在 Wi-Fi/BLE…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：Tabnine 在 Wi-Fi/BLE…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：Tabnine 在 Wi-Fi/BLE…」核对：核验 Tabnine 官方价格/版本/许可/数据条款… | 是否满足「核验 Tabnine 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `安装对应 IDE 插件后登录或配置自托管 endpoint` 输出/日志 | 通过 / 需复核（D01-deepen-026） |
| 检查维度 5 | 「深化：Tabnine 在 Wi-Fi/BLE…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `安装对应 IDE 插件后登录或配置自托管 endpoint` 输出/日志 | 通过 / 需复核（D01-deepen-026） |

## 预算与权限边界表（D01-deepen-026）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1064 token / 输出约 304 token | 按示例单价折算 USD 0.000684；种子 3544 示例：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（示例单价折算 USD 0.000684） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -64 dBm，帧长 72 B，CRC16=0xAA58 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-026 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D01-deepen-026）

- **误区 1：** 把「企业控制台可关闭代码片段上传、设定敏感文件排除、限制外部模型；本地补全默认在边界内运行，Chat…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-026）。纠正：提供零留存与私有部署选项；训练数据政策按产品档位与企业协议，企业可禁用共享模型只用私有模型。（记录 D01-deepen-026）。
- **误区 2：** 未核对版本与来源就引用参数：Tabnine 文档的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D01-deepen-026）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D01-deepen-026）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖提供零留存与私有部署选项；训练数据政策按产品档位与企业协议…，必须保留失败输出与 diff（D01-deepen-026）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-026）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3544 示例：帧长 72 B、CRC16=0xAA58、RSSI -64 dBm、退避 16 s、输入约 1064 token/输出约 304 token（示例单价折算 USD 0.000684） 仅作口径说明，上板需仪器与环境记录（D01-deepen-026）。纠正：企业控制台可关闭代码片段上传、设定敏感文件排除、限制外部模型；本地补全默认在边界内运行，Chat 工具能力按产品版本。（记录 D01-deepen-026）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-026）。纠正：提供零留存与私有部署选项；训练数据政策按产品档位与企业协议，企业可禁用共享模型只用私有模型。（记录 D01-deepen-026）。

## 签字前检查（D01-deepen-026）

- [ ] 核验 Tabnine 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-026）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-026）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-026）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-026）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-026）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-026）
- [ ] 已保存 `安装对应 IDE 插件后登录或配置自托管 endpoint` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-026）
- [ ] 已核对 Tabnine 文档的适用版本/章节并标注来源（D01-deepen-026）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-026）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-026）

## 关联阅读（D01-deepen-026）

- 基础页：[r05-026-tool-26-capture-perm.md](r05-026-tool-26-capture-perm.md)
- 同模块关联：[r05-deepen-017-tool-17-team-seat-cross-tool.md](r05-deepen-017-tool-17-team-seat-cross-tool.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-deepen-026）

以下来源用于「深化：Tabnine 在 Wi-Fi/BLE/MQTT 项目中的…」 口径核对（记录 D01-deepen-026），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Tabnine 文档：[https://docs.tabnine.com/](https://docs.tabnine.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-026）
- Tabnine 定价：[https://www.tabnine.com/pricing/](https://www.tabnine.com/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-026）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-026）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-026）

---

**上一篇**：[Emacs AI（gptel / Aidermacs） 选型速查：网络出口、代理与离线回退](./r05-deepen-025-tool-25-egress-offline-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-001-claude](./r06-001-claude.md)
