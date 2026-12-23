---
title: "深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-015-hypothesis-loop-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移

「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-015）。本页按假设清单与单变量实验组织：验收命令为 `bluetoothctl`，通过标准为「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）（补充：见「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 6513 示例：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（示例单价折算 USD 0.000842）。

## 对象、参数与验收锚点：深化：假设清单与单变量实验：BLE…（D05-deepen-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D05-deepen-015 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-015 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D05-deepen-015 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D05-deepen-015 |
| 主验证命令 | `bluetoothctl` · 记录 D05-deepen-015 |
| 验收指标 | 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。· 记录 D05-deepen-015 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D05-deepen-015 |

## 故障现象与参数对照：深化：假设清单与单变量实验：BLE GATT…（D05-deepen-015）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D05-deepen-015） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6513 示例：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（示例单价折算 USD 0.000842） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-015 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-015）

- **事实 1：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-015）
- **事实 2：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D05-deepen-015）
- **事实 3：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-015）
- **事实 4：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-deepen-015）
- **事实 5：** nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-015）
- **事实 6：** 每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-deepen-015）
- **事实 7：** 实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-deepen-015）
- **事实 8：** 优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-deepen-015）
- **事实 9：** 连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-deepen-015）
- **事实 10：** 种子 6513 示例：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（示例单价折算 USD 0.000842）（D05-deepen-015）

## 场景拆解与适用边界：深化：假设清单与单变量实验：BLE…（D05-deepen-015）

把「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位…」当作一次可复跑的小工程（D05-deepen-015）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用假设清单与单变量实验固定变量。（记录 S6513-1388/1） 若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D05-deepen-015）。（记录 S6513-1388/2）

具体到 D05-deepen-015：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms。在 D05-deepen-015 的核查（编号 S6513-1388）中，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024。复核 D05-deepen-015 时逐字确认：CCCD 没有写入或写入了错误句柄（S6513-1388）。

在 BLE GATT/GAP 连接与通知任务里，特征长度/偏移校验缺失返回 0x0D，随后用 D05-deepen-015/S6513-1388 的记录对照预期。结合 BLE GATT/GAP 连接与通知的现场条件，列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）；在 D05-deepen-015 中以 `bluetoothctl` 复验并登记 S6513-1388。编号 S6513-1388（D05-deepen-015）的算例条件：CRC16=0x0021，帧长 41 B，信号 -63 dBm，重试退避 8 s，预算 1233+393 token（USD 0.000842）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期（补充：见「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移」）。（记录 S6513-1388/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6513-1388/4）

具体到 D05-deepen-015：执行实验并记录预测 vs 实际；淘汰被证伪假设。从 BLE GATT/GAP 连接与通知的观测点出发，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节（补充：见「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移」）。（D05-deepen-015）；D05-deepen-015 的复跑结果记入 S6513-1388。围绕 D05-deepen-015，CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-015）；该条对应记录编号 S6513-1388（补充：见「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移」）。对 D05-deepen-015 的预算口径（S6513-1388）：输入 1233 token、输出 393 token、折算 USD 0.000842；伴随 0x0021/41 B/-63 dBm/8 s 的复算参数。

面向 BLE GATT/GAP 连接与通知的「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位…」（D05-deepen-015）：先列假设清单与单变量实验的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果。（记录 S6513-1388/5） 本页 D05-deepen-015 的种子算例（S6513-1388）：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（USD 0.000842）。遗留项须写清影响范围、临时绕过方式与到期复查日；D05-deepen-015 记录不得只留结论。（记录 S6513-1388/6）

围绕 D05-deepen-015，nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-015）；该条对应记录编号 S6513-1388（补充：见「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移」）。针对假设清单与单变量实验的落地：实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-deepen-015）；把 D05-deepen-015 的判定结果写入 S6513-1388。在 D05-deepen-015 的证据表中补一行：连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-deepen-015）（编号 S6513-1388）。

## 关键结论与口径（8 条）（D05-deepen-015）

1. **范围与完成定义。** 处理「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位…」时先固定完成定义：以 `bluetoothctl` 复跑并满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D05-deepen-015：对象 BLE GATT/GAP 连接与通知，方法假设清单与单变量实验，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 hypothesis-loop-ble-gatt-team-seat，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6513 示例：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（示例单价折算 USD 0.000842）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-015：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-015：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-015）：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-015）：连接参数与手机策略不兼容导致监督超时；次级风险 CCCD 没有写入或写入了错误句柄。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-015）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-015）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-deepen-015）

以下命令按 BLE GATT/GAP 连接与通知与假设清单与单变量实验的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-015）（补充：见「深化：假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成本与退出迁移」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
nrfutil device list && west build -b nrf52840dk_nrf52840 && west flash
# 假设清单与单变量实验 记录：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6513 示例：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（示例单价折算 USD 0.000842）
sha256sum evidence_D05-deepen-015.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-015）

```text
# 观测点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流
# 假设 1：连接参数与手机策略不兼容导致监督超时
# 假设 2：CCCD 没有写入或写入了错误句柄
# 预期日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms
# 注入/回退：把 timeout 设为 100 ms 复现断连 → 采集证据 → 恢复环境
# 判定：连接保持 10 min 无断开
# 方法要点：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；为每个假设设计单变量实验与观测指标（日志/抓包/电流）。
```

## 判定矩阵与证据（D05-deepen-015）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：假设清单与单变量实验：BLE GATT/GAP…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：假设清单与单变量实验：BLE GATT/GAP…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：假设清单与单变量实验：BLE GATT/GAP…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：假设清单与单变量实验：BLE GATT/GAP…」核对：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。| 是否满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-015） |
| 检查维度 5 | 「深化：假设清单与单变量实验：BLE GATT/GAP…」核对：为每个假设设计单变量实验与观测指标（日志/抓包/电流）。| 是否满足「为每个假设设计单变量实验与观测指标（日志/抓包/电流）。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-015） |

## 预算、重试与时间口径（D05-deepen-015）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1233 token / 输出约 393 token | 按示例单价折算 USD 0.000842；种子 6513 示例：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（示例单价折算 USD 0.000842） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -63 dBm，帧长 41 B，CRC16=0x0021 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-015 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-deepen-015）

- **误区 1：** 把「连接参数与手机策略不兼容导致监督超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-015）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-015）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D05-deepen-015）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D05-deepen-015）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CCCD 没有写入或写入了错误句柄，必须保留失败输出与 diff（D05-deepen-015）。纠正：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（记录 D05-deepen-015）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6513 示例：帧长 41 B、CRC16=0x0021、RSSI -63 dBm、退避 8 s、输入约 1233 token/输出约 393 token（示例单价折算 USD 0.000842） 仅作口径说明，上板需仪器与环境记录（D05-deepen-015）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D05-deepen-015）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-015）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-015）。

## 签字前检查（D05-deepen-015）

- [ ] 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。（D05-deepen-015）
- [ ] 为每个假设设计单变量实验与观测指标（日志/抓包/电流）。（D05-deepen-015）
- [ ] 执行实验并记录预测 vs 实际；淘汰被证伪假设。（D05-deepen-015）
- [ ] 收敛到根因后补回归用例，并更新排查手册。（D05-deepen-015）
- [ ] 连接保持 10 min 无断开（D05-deepen-015）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D05-deepen-015）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-015）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D05-deepen-015）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-015）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-015）

## 参考与互链（D05-deepen-015）

- 基础页：[r05-015-hypothesis-loop-ble-gatt.md](r05-015-hypothesis-loop-ble-gatt.md)
- 同模块关联：[r05-deepen-099-register-diff-at-uart-team-seat.md](r05-deepen-099-register-diff-at-uart-team-seat.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-015）

以下来源用于「深化：假设清单与单变量实验：BLE GATT/GAP…」 口径核对（记录 D05-deepen-015），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-015）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-015）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-015）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-015）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-015）

---

**上一篇**：[BLE GATT/GAP 连接与通知：Git Bisect 二分定位排错手册——模型路由、](./r05-deepen-014-git-bisect-ble-gatt-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、](./r05-deepen-016-context-pack-ble-gatt-audit-license.md)
