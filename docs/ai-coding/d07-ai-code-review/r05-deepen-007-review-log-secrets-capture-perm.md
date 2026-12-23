---
title: "深化：BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d07-ai-code-review/r05-007-review-log-secrets.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审批与沙箱

「深化：BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-deepen-007）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `grep -rnE 'password|passwd|token|secret|private_key' --include…`，通过标准为「日志中无明文凭据」，核验日期 2026-12-16；算例口径种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556）。

## 对象、参数与验收锚点：深化：BLE GATT/GAP…（D07-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D07-deepen-007 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-007 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D07-deepen-007 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D07-deepen-007 |
| 主验证命令 | `grep -rnE 'password\|passwd\|token\|secret\|private_key' --include…` · 记录 D07-deepen-007 |
| 验收指标 | 日志中无明文凭据 · 记录 D07-deepen-007 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D07-deepen-007 |

## 协议参数与错误码速查：深化：BLE GATT/GAP…（D07-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D07-deepen-007） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-deepen-007 的版本、链接与复查周期 |

## 10 条具体事实（D07-deepen-007）

- **事实 1：** 禁止日志打印 Wi-Fi 密码、MQTT password、TLS 私钥、Authorization header、session token 与完整 MAC/IMEI。（D07-deepen-007）
- **事实 2：** 错误日志打印配置时应过滤 password/passwd/token/secret/key 字段，只保留字段名与长度。（D07-deepen-007）
- **事实 3：** 抓包归档前用脚本脱敏或仅保存协议头，pcap 中 EAPOL/HTTP Basic/MQTT CONNECT 可能含凭据。（D07-deepen-007）
- **事实 4：** 提交给 AI 的日志/抓包必须经过脱敏扫描（正则+关键字）并保留脱敏记录。（D07-deepen-007）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D07-deepen-007）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D07-deepen-007）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D07-deepen-007）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D07-deepen-007）
- **事实 9：** 审查日志、错误上报、抓包与 AI 上下文中的密钥、口令与隐私脱敏：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D07-deepen-007）
- **事实 10：** 种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556）（D07-deepen-007）

## 对象拆解与边界：深化：BLE GATT/GAP…（D07-deepen-007）

页面 D07-deepen-007 以 BLE GATT/GAP 连接与通知为中心，不做范围外改动；主线抓包/串口命令审批与沙箱，种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556）。（记录 S7755-3234/1） 团队复用时把本页的检查清单和模板放入 BLE GATT/GAP 连接与通知的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S7755-3234/2）

复核 D07-deepen-007 时逐字确认：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）（S7755-3234）。本页证据要求写明：典型故障现象：连接后约 30 s 断开，并据此记录 S7755-3234。具体到 D07-deepen-007：典型故障现象：notify 不触发或丢包。

从 BLE GATT/GAP 连接与通知的观测点出发，日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；D07-deepen-007 的复跑结果记入 S7755-3234。在执行记录中补充：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024，并由 D07-deepen-007 的验收清单核对（S7755-3234）。本页 D07-deepen-007 的种子算例（S7755-3234）：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（USD 0.000556）。

把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「深化：BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审批与沙箱」）。（记录 S7755-3234/3） 记录 D07-deepen-007 的下一步：按 `grep -rnE 'password|passwd|token|secret|private_key' --include…` 复跑并保存输出；若仍失败，把调试日志打印完整 MQTT CONNECT 报文写成最小反例。（记录 S7755-3234/4）

现场核对项（D07-deepen-007）：异常堆栈回传环境变量含 token，同时保留 S7755-3234 的原始输出。另一条可核验信息：AI 对话粘贴含密钥的完整配置；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D07-deepen-007 / S7755-3234）。在 D07-deepen-007 的核查（编号 S7755-3234）中，脱敏脚本纳入 CI 门禁。记录 D07-deepen-007/S7755-3234 的示例参数：83 B 帧、0x64DB 校验、-40 dBm、1 s 退避、1075/195 token（USD 0.000556）。

D07-deepen-007 记录的对象为 BLE GATT/GAP 连接与通知，主验证命令 `grep -rnE 'password|passwd|token|secret|private_key' --include…`；本文用抓包/串口命令审批与沙箱组织事实、操作与反例，种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556）。（记录 S7755-3234/5） 编号 S7755-3234（D07-deepen-007）的算例条件：CRC16=0x64DB，帧长 83 B，信号 -40 dBm，重试退避 1 s，预算 1075+195 token（USD 0.000556）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审批与沙箱」）。（记录 S7755-3234/6）

复核清单第 D07-deepen-007 项：运行日志脱敏脚本检查输出是否含模式命中（编号 S7755-3234）。从 BLE GATT/GAP 连接与通知的观测点出发，禁止日志打印 Wi-Fi 密码、MQTT password、TLS 私钥、Authorization header、session token 与完整 MAC/IMEI。（D07-deepen-007）；D07-deepen-007 的复跑结果记入 S7755-3234。在 D07-deepen-007 的证据表中补一行：抓包归档前用脚本脱敏或仅保存协议头，pcap 中 EAPOL/HTTP Basic/MQTT CONNECT 可能含凭据。（D07-deepen-007）（编号 S7755-3234）。

## 方法要点（8 条）（D07-deepen-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -rnE 'password|passwd|token|secret|private_key' --include…` 的退出码/摘要，再决定是否修改配置或代码。记录 D07-deepen-007：对象 BLE GATT/GAP 连接与通知，方法抓包/串口命令审批与沙箱，验收命令 `grep -rnE 'password|passwd|token|secret|private_key' --include…`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `grep -rnE 'password|passwd|token|secret|private_key' --include…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 review-log-secrets-capture-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556） 仅用于说明计算口径。核验口径 D07-deepen-007：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -rnE 'password|passwd|token|secret|private_key' --include…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D07-deepen-007：先执行 `grep -rnE 'password|passwd|token|secret|private_key' --include…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D07-deepen-007）：日志中无明文凭据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D07-deepen-007）：调试日志打印完整 MQTT CONNECT 报文；次级风险异常堆栈回传环境变量含 token。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D07-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -rnE 'password|passwd|token|secret|private_key' --include…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D07-deepen-007）：下次重跑 `grep -rnE 'password|passwd|token|secret|private_key' --include…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D07-deepen-007）

以下命令按 BLE GATT/GAP 连接与通知与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D07-deepen-007）（补充：见「深化：BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审批与沙箱」）。

```bash
grep -rnE 'password|passwd|token|secret|private_key' --include='*.c' --include='*.py' .
tshark -r cap.pcap -Y 'mqtt.msgtype == 1 || http.authorization' -V | head -40
git grep -nE 'BEGIN (RSA |EC )?PRIVATE KEY'
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556）
sha256sum evidence_D07-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-deepen-007）

```json
{
  "topic": "review-log-secrets",
  "domain": "ble-gatt",
  "steps": [
    "扫描代码中的 printf/ESP_LOG 与敏感变量。",
    "运行日志脱敏脚本检查输出是否含模式命中。"
  ],
  "checks": [
    "日志中无明文凭据",
    "pcap 脱敏后复查 0 命中",
    "密钥不在仓库与镜像"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D07-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知场景下的日…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知场景下的日…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知场景下的日…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知场景下的日…」核对：日志中无明文凭据 | 是否满足「日志中无明文凭据」 | 命令 `grep -rnE 'password\|passwd\|token\|secret\|priv… | 通过 / 需复核（D07-deepen-007） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知场景下的日…」核对：pcap 脱敏后复查 0 命中 | 是否满足「pcap 脱敏后复查 0 命中」 | 命令 `grep -rnE 'password\|passwd\|token\|secret\|priv… | 通过 / 需复核（D07-deepen-007） |

## 资源与成本口径（D07-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1075 token / 输出约 195 token | 按示例单价折算 USD 0.000556；种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 83 B，CRC16=0x64DB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D07-deepen-007）

- **误区 1：** 把「调试日志打印完整 MQTT CONNECT 报文」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-deepen-007）。纠正：异常堆栈回传环境变量含 token（记录 D07-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D07-deepen-007）。纠正：pcap 含 WPA 握手可离线爆破弱口令（记录 D07-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖异常堆栈回传环境变量含 token，必须保留失败输出与 diff（D07-deepen-007）。纠正：AI 对话粘贴含密钥的完整配置（记录 D07-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7755 示例：帧长 83 B、CRC16=0x64DB、RSSI -40 dBm、退避 1 s、输入约 1075 token/输出约 195 token（示例单价折算 USD 0.000556） 仅作口径说明，上板需仪器与环境记录（D07-deepen-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D07-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-deepen-007）。纠正：CCCD 没有写入或写入了错误句柄（记录 D07-deepen-007）。

## 交付前自查（D07-deepen-007）

- [ ] 日志中无明文凭据（D07-deepen-007）
- [ ] pcap 脱敏后复查 0 命中（D07-deepen-007）
- [ ] 密钥不在仓库与镜像（D07-deepen-007）
- [ ] 脱敏脚本纳入 CI 门禁（D07-deepen-007）
- [ ] 连接保持 10 min 无断开（D07-deepen-007）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D07-deepen-007）
- [ ] 已保存 `grep -rnE 'password|passwd|token|secret|private_key' --include…` 的原始输出、退出码与版本/日期（2026-12-16…（D07-deepen-007）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D07-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-deepen-007）

## 相关页面（D07-deepen-007）

- 基础页：[r05-007-review-log-secrets.md](r05-007-review-log-secrets.md)
- 同模块关联：[r05-deepen-009-review-isr-dma-race-routing-context.md](r05-deepen-009-review-isr-dma-race-routing-context.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与访问日期（D07-deepen-007）

以下来源用于「深化：BLE GATT/GAP 连接与通知场景下的日志与抓包中的…」 口径核对（记录 D07-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-007）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-007）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-007）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-007）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-007）

---

**上一篇**：[Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线](./r05-deepen-006-review-socket-leak-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外](./r05-deepen-008-review-ota-signature-mcp-perm.md)
