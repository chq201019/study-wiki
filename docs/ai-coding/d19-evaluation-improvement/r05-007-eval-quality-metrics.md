---
title: "BLE GATT/GAP 连接与通知场景下的质量指标体系"
description: "定义并采集根因准确率、引用准确率、幻觉率、修复率与用户返工率；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知场景下的质量指标体系

「BLE GATT/GAP 连接与通知场景下的质量指标体系」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-new-007）。本页按质量指标体系组织：验收命令为 `python3 tools/metrics_report.py --week 2026-12-14`，通过标准为「指标字典完整」，核验日期 2026-12-16；算例口径种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596）。

## 对象、参数与验收锚点：BLE GATT/GAP 连接与通知场景…（D19-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D19-new-007 |
| 主题焦点 | 定义并采集根因准确率、引用准确率、幻觉率、修复率与用户返工率；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 /… · 记录 D19-new-007 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D19-new-007 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D19-new-007 |
| 主验证命令 | `python3 tools/metrics_report.py --week 2026-12-14` · 记录 D19-new-007 |
| 验收指标 | 指标字典完整 · 记录 D19-new-007 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D19-new-007 |

## 关键字段与命令速查表：BLE GATT/GAP 连接与通知场景下的…（D19-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D19-new-007） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-new-007 的版本、链接与复查周期 |

## 数据与来源事实（D19-new-007）

- **事实 1：** 指标定义清晰可计算：分母/分子/采样方式/时间窗。（D19-new-007）
- **事实 2：** 自动指标（测试通过、JSON 合法、引用可定位）+ 人工抽检（根因正确性、可读性）。（D19-new-007）
- **事实 3：** 按周/月看趋势与分位数（p50/p90），避免只报平均。（D19-new-007）
- **事实 4：** 指标与业务结果关联（如平均排障时长、回归缺陷数）。（D19-new-007）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-new-007）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-new-007）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D19-new-007）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-new-007）
- **事实 9：** 定义并采集根因准确率、引用准确率、幻觉率、修复率与用户返工率：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-new-007）
- **事实 10：** 种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596）（D19-new-007）

## 适用场景与风险边界：BLE GATT/GAP 连接与通知场景…（D19-new-007）

D19-new-007 记录的对象为 BLE GATT/GAP 连接与通知，主验证命令 `python3 tools/metrics_report.py --week 2026-12-14`；本文用质量指标体系组织事实、操作与反例，种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596）。（记录 S9877-1714/1） 若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D19-new-007）。（记录 S9877-1714/2）

现场核对项（D19-new-007）：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms，同时保留 S9877-1714 的原始输出。围绕 D19-new-007，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；该条对应记录编号 S9877-1714。复核 D19-new-007 时逐字确认：自动指标（测试通过、JSON 合法、引用可定位）+ 人工抽检（根因正确性、可读性）。（D19-new-007）（S9877-1714）。

在执行记录中补充：按周/月看趋势与分位数（p50/p90），避免只报平均。（D19-new-007），并由 D19-new-007 的验收清单核对（S9877-1714）。针对质量指标体系的落地：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-new-007）；把 D19-new-007 的判定结果写入 S9877-1714。本页 S9877-1714 复算样例：0x1A05（CRC16）、45 B 载荷、-72 dBm、4 s、397/397 token、USD 0.000596，记录于 D19-new-007。

如果 Bluetooth SIG 规范页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「BLE GATT/GAP 连接与通知场景下的质量指标体系」）。（记录 S9877-1714/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S9877-1714/4）

记录 D19-new-007 的关键前提：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D19-new-007）；对应 S9877-1714 的证据文件。另一条可核验信息：定义并采集根因准确率、引用准确率、幻觉率、修复率与用户返工率：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-new-007）；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D19-new-007 / S9877-1714）。将 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节列为 D19-new-007 的必填证据（编号 S9877-1714）。编号 S9877-1714（D19-new-007）的算例条件：CRC16=0x1A05，帧长 45 B，信号 -72 dBm，重试退避 4 s，预算 397+397 token（USD 0.000596）。

把「BLE GATT/GAP 连接与通知场景下的质量指标体系」当作一次可复跑的小工程（D19-new-007）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用质量指标体系固定变量。（记录 S9877-1714/5） 本页 S9877-1714 复算样例：0x1A05（CRC16）、45 B 载荷、-72 dBm、4 s、397/397 token、USD 0.000596，记录于 D19-new-007。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「BLE GATT/GAP 连接与通知场景下的质量指标体系」）。（记录 S9877-1714/6）

具体到 D19-new-007：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）。执行质量指标体系时注意：典型故障现象：连接后约 30 s 断开；最终由 D19-new-007 的清单核验（S9877-1714）。现场记录要点：典型故障现象：notify 不触发或丢包；填写时附上 D19-new-007 与编号 S9877-1714。

## 关键结论与口径（8 条）（D19-new-007）

1. **范围与完成定义。** 处理「BLE GATT/GAP 连接与通知场景下的质量指标体系」时先固定完成定义：以 `python3 tools/metrics_report.py --week 2026-12-14` 复跑并满足「指标字典完整」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D19-new-007：对象 BLE GATT/GAP 连接与通知，方法质量指标体系，验收命令 `python3 tools/metrics_report.py --week 2026-12-14`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 eval-quality-metrics，来源锚点 Bluetooth SIG 规范页，算例/预算种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-new-007：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-new-007：先执行 `python3 tools/metrics_report.py --week 2026-12-14` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D19-new-007）：指标字典完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D19-new-007）：指标无明确定义不可比；次级风险只看均值忽略尾部。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596） 记录。边界记录（D19-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D19-new-007）：下次重跑 `python3 tools/metrics_report.py --week 2026-12-14`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D19-new-007）

以下命令按 BLE GATT/GAP 连接与通知与质量指标体系的路径改写后执行，输出与版本需保存到证据目录（记录 D19-new-007）。

```bash
python3 tools/metrics_report.py --week 2026-12-14
python3 tools/metrics_quality.py --source runs/ --out metrics.json
python3 -c 'import json;d=json.load(open("metrics.json"));print(d)'
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596）
sha256sum evidence_D19-new-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-new-007）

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

## 核对、判定与证据矩阵（D19-new-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「BLE GATT/GAP 连接与通知场景下的质量指标…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「BLE GATT/GAP 连接与通知场景下的质量指标…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「BLE GATT/GAP 连接与通知场景下的质量指标…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「BLE GATT/GAP 连接与通知场景下的质量指标…」核对：指标字典完整 | 是否满足「指标字典完整」 | 命令 `python3 tools/metrics_report.py --week… | 通过 / 需复核（D19-new-007） |
| 检查维度 5 | 「BLE GATT/GAP 连接与通知场景下的质量指标…」核对：自动+人工结合 | 是否满足「自动+人工结合」 | 命令 `python3 tools/metrics_report.py --week… | 通过 / 需复核（D19-new-007） |

## 成本与时间口径（D19-new-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 397 token / 输出约 397 token | 按示例单价折算 USD 0.000596；种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 45 B，CRC16=0x1A05 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-new-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D19-new-007）

- **误区 1：** 把「指标无明确定义不可比」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-new-007）。纠正：只看均值忽略尾部（记录 D19-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D19-new-007）。纠正：人工抽检样本偏差（记录 D19-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖只看均值忽略尾部，必须保留失败输出与 diff（D19-new-007）。纠正：指标与业务脱节（记录 D19-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9877 示例：帧长 45 B、CRC16=0x1A05、RSSI -72 dBm、退避 4 s、输入约 397 token/输出约 397 token（示例单价折算 USD 0.000596） 仅作口径说明，上板需仪器与环境记录（D19-new-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D19-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-new-007）。纠正：CCCD 没有写入或写入了错误句柄（记录 D19-new-007）。

## 验收检查清单（D19-new-007）

- [ ] 指标字典完整（D19-new-007）
- [ ] 自动+人工结合（D19-new-007）
- [ ] 趋势/分位可见（D19-new-007）
- [ ] 异常有专项跟进（D19-new-007）
- [ ] 连接保持 10 min 无断开（D19-new-007）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D19-new-007）
- [ ] 已保存 `python3 tools/metrics_report.py --week 2026-12-14` 的原始输出、退出码与版本/日期（2026-12-16）（D19-new-007）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D19-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-new-007）

## 关联阅读（D19-new-007）

- 配套深化页：[r05-deepen-007-eval-quality-metrics-capture-perm.md](r05-deepen-007-eval-quality-metrics-capture-perm.md)
- 同模块关联：[r05-010-eval-continuous-improve.md](r05-010-eval-continuous-improve.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 引用来源与核验（D19-new-007）

以下来源用于「BLE GATT/GAP 连接与通知场景下的质量指标体系」 口径核对（记录 D19-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）

---

**上一篇**：[评测回归门禁：RTOS 网络崩溃实战](./r05-006-eval-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[成本/延迟评测——面向LoRaWAN的操作与验收](./r05-008-eval-cost-latency.md)
