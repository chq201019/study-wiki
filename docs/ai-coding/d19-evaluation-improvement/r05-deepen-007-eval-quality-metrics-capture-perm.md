---
title: "深化：BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「BLE GATT/GAP 连接与通知场景下的质量指标体系」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-007-eval-quality-metrics.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱

「深化：BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-007）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `python3 tools/metrics_report.py --week 2026-12-14`，通过标准为「指标字典完整」，核验日期 2026-12-16；算例口径种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615）。

## 输入与约束锚点：深化：BLE GATT/GAP…（D19-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D19-deepen-007 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「BLE GATT/GAP 连接与通知场景下的质量指标体系」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-007 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D19-deepen-007 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D19-deepen-007 |
| 主验证命令 | `python3 tools/metrics_report.py --week 2026-12-14` · 记录 D19-deepen-007 |
| 验收指标 | 指标字典完整 · 记录 D19-deepen-007 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D19-deepen-007 |

## 现场速查卡：深化：BLE GATT/GAP…（D19-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D19-deepen-007） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-007 的版本、链接与复查周期 |

## 可核验事实（10 条）（D19-deepen-007）

- **事实 1：** 指标定义清晰可计算：分母/分子/采样方式/时间窗。（D19-deepen-007）
- **事实 2：** 自动指标（测试通过、JSON 合法、引用可定位）+ 人工抽检（根因正确性、可读性）。（D19-deepen-007）
- **事实 3：** 按周/月看趋势与分位数（p50/p90），避免只报平均。（D19-deepen-007）
- **事实 4：** 指标与业务结果关联（如平均排障时长、回归缺陷数）。（D19-deepen-007）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-deepen-007）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-deepen-007）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D19-deepen-007）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-deepen-007）
- **事实 9：** 定义并采集根因准确率、引用准确率、幻觉率、修复率与用户返工率：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-deepen-007）
- **事实 10：** 种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615）（D19-deepen-007）

## 适用场景与风险边界：深化：BLE GATT/GAP…（D19-deepen-007）

对「深化：BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱」而言（D19-deepen-007），最省时间的顺序是先核对 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按抓包/串口命令审批与沙箱执行并保留 `python3 tools/metrics_report.py --week 2026-12-14` 的原始输出。（记录 S9890-8573/1） 操作时先读 Bluetooth SIG 规范页的版本与章节，再对照本地 `python3 tools/metrics_report.py --week 2026-12-14` 输出；若结果不符，回到 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 检查配置差异。（记录 S9890-8573/2）

对 D19-deepen-007 的验收而言，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；核对通过后登记 S9890-8573。围绕 D19-deepen-007，连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；该条对应记录编号 S9890-8573。在 D19-deepen-007 的证据表中补一行：典型故障现象：连接后约 30 s 断开（编号 S9890-8573）。

针对抓包/串口命令审批与沙箱的落地：典型故障现象：写特征返回 ATT 0x0D；把 D19-deepen-007 的判定结果写入 S9890-8573。从风险控制角度，日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；在 D19-deepen-007 中把它写成失败注入或回归用例（S9890-8573）。记录 D19-deepen-007/S9890-8573 的示例参数：58 B 帧、0x4802 校验、-85 dBm、1 s 退避、410/410 token（USD 0.000615）。

如果 Bluetooth SIG 规范页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱」）。（记录 S9890-8573/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S9890-8573/4）

复核 D19-deepen-007 时逐字确认：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024（S9890-8573）。面向 BLE GATT/GAP 连接与通知，自动指标（测试通过、JSON 合法、引用可定位）+ 人工抽检（根因正确性、可读性）。（D19-deepen-007）；若偏差超阈值，按 D19-deepen-007 的步骤回退（S9890-8573）。检查 D19-deepen-007 时不要漏掉：指标与业务结果关联（如平均排障时长、回归缺陷数）。（D19-deepen-007）；把它对应到编号 S9890-8573 的命令输出。编号 S9890-8573（D19-deepen-007）的算例条件：CRC16=0x4802，帧长 58 B，信号 -85 dBm，重试退避 1 s，预算 410+410 token（USD 0.000615）。

本页 D19-deepen-007 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕抓包/串口命令审批与沙箱收集可验证证据，种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615）。（记录 S9890-8573/5） 编号 S9890-8573（D19-deepen-007）的算例条件：CRC16=0x4802，帧长 58 B，信号 -85 dBm，重试退避 1 s，预算 410+410 token（USD 0.000615）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱」）。（记录 S9890-8573/6）

围绕 D19-deepen-007，BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-deepen-007）；该条对应记录编号 S9890-8573。执行抓包/串口命令审批与沙箱时注意：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-deepen-007）；最终由 D19-deepen-007 的清单核验（S9890-8573）。现场核对项（D19-deepen-007）：种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615）（D19-deepen-007），同时保留 S9890-8573 的原始输出。

## 核心操作要点（8 条）（D19-deepen-007）

1. **范围与完成定义。** 「深化：BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法抓包/串口命令审批与沙箱，禁止把示例值当实测，任何范围外优化另立任务。记录 D19-deepen-007：对象 BLE GATT/GAP 连接与通知，方法抓包/串口命令审批与沙箱，验收命令 `python3 tools/metrics_report.py --week 2026-12-14`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `python3 tools/metrics_report.py --week 2026-12-14` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 eval-quality-metrics-capture-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-deepen-007：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-deepen-007：先执行 `python3 tools/metrics_report.py --week 2026-12-14` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D19-deepen-007）：指标字典完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：指标无明确定义不可比；次级风险：只看均值忽略尾部。两者都应写成反例/失败注入并加入回归集。反例记录（D19-deepen-007）：指标无明确定义不可比；次级风险只看均值忽略尾部。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D19-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/metrics_report.py --week 2026-12-14` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D19-deepen-007）：下次重跑 `python3 tools/metrics_report.py --week 2026-12-14`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D19-deepen-007）

以下命令按 BLE GATT/GAP 连接与通知与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-007）（补充：见「深化：BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱」）。

```bash
python3 tools/metrics_report.py --week 2026-12-14
python3 tools/metrics_quality.py --source runs/ --out metrics.json
python3 -c 'import json;d=json.load(open("metrics.json"));print(d)'
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615）
sha256sum evidence_D19-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-007）

```json
{
  "topic": "eval-quality-metrics",
  "domain": "ble-gatt",
  "steps": [
    "定义指标字典与数据来源。",
    "埋点/日志采集并清洗。"
  ],
  "checks": [
    "指标字典完整",
    "自动+人工结合",
    "趋势/分位可见"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D19-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知场景下的质…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知场景下的质…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知场景下的质…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知场景下的质…」核对：指标字典完整 | 是否满足「指标字典完整」 | 命令 `python3 tools/metrics_report.py --week… | 通过 / 需复核（D19-deepen-007） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知场景下的质…」核对：自动+人工结合 | 是否满足「自动+人工结合」 | 命令 `python3 tools/metrics_report.py --week… | 通过 / 需复核（D19-deepen-007） |

## token/重试预算表（D19-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 410 token / 输出约 410 token | 按示例单价折算 USD 0.000615；种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -85 dBm，帧长 58 B，CRC16=0x4802 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D19-deepen-007）

- **误区 1：** 把「指标无明确定义不可比」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-007）。纠正：只看均值忽略尾部（记录 D19-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D19-deepen-007）。纠正：人工抽检样本偏差（记录 D19-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖只看均值忽略尾部，必须保留失败输出与 diff（D19-deepen-007）。纠正：指标与业务脱节（记录 D19-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9890 示例：帧长 58 B、CRC16=0x4802、RSSI -85 dBm、退避 1 s、输入约 410 token/输出约 410 token（示例单价折算 USD 0.000615） 仅作口径说明，上板需仪器与环境记录（D19-deepen-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D19-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-007）。纠正：CCCD 没有写入或写入了错误句柄（记录 D19-deepen-007）。

## 交付前自查（D19-deepen-007）

- [ ] 指标字典完整（D19-deepen-007）
- [ ] 自动+人工结合（D19-deepen-007）
- [ ] 趋势/分位可见（D19-deepen-007）
- [ ] 异常有专项跟进（D19-deepen-007）
- [ ] 连接保持 10 min 无断开（D19-deepen-007）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D19-deepen-007）
- [ ] 已保存 `python3 tools/metrics_report.py --week 2026-12-14` 的原始输出、退出码与版本/日期（2026-12-16）（D19-deepen-007）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D19-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-007）

## 延伸阅读（D19-deepen-007）

- 基础页：[r05-007-eval-quality-metrics.md](r05-007-eval-quality-metrics.md)
- 同模块关联：[r05-deepen-001-eval-set-design-cross-tool.md](r05-deepen-001-eval-set-design-cross-tool.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 引用来源与核验（D19-deepen-007）

以下来源用于「深化：BLE GATT/GAP 连接与通知场景下的质量指标体系—…」 口径核对（记录 D19-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-007）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-007）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-007）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-007）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-007）

---

**上一篇**：[评测回归门禁：RTOS 网络崩溃实战——网络出口、代理与离线回退](./r05-deepen-006-eval-regression-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发](./r05-deepen-008-eval-cost-latency-mcp-perm.md)
