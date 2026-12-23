---
title: "抓包分析准确率评测——面向BLE GATT的操作与验收"
description: "评估模型/工具对 pcap 异常（重传/断连/握手失败）的识别准确率；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 +…（核验日期 2026-12-16）。"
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

# 抓包分析准确率评测——面向BLE GATT的操作与验收

「抓包分析准确率评测——面向BLE GATT的操作与验收」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-new-003）。本页按抓包分析准确率评测组织：验收命令为 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…`，通过标准为「引用帧号存在率 100%」，核验日期 2026-12-16；算例口径种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009）。

## 场景锚点与输入事实：抓包分析准确率评测——面向BLE…（D19-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D19-new-003 |
| 主题焦点 | 评估模型/工具对 pcap 异常（重传/断连/握手失败）的识别准确率；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 /… · 记录 D19-new-003 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D19-new-003 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D19-new-003 |
| 主验证命令 | `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` · 记录 D19-new-003 |
| 验收指标 | 引用帧号存在率 100% · 记录 D19-new-003 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D19-new-003 |

## 关键字段与命令速查表：抓包分析准确率评测——面向BLE…（D19-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D19-new-003） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-new-003 的版本、链接与复查周期 |

## 核验事实列表（D19-new-003）

- **事实 1：** 构建带标注的 pcap 集：每份标注异常类型、关键帧号、根因与期望下一步。（D19-new-003）
- **事实 2：** 指标：异常识别准确率/召回率、帧号引用正确率、误报率。（D19-new-003）
- **事实 3：** 模型结论必须可定位到帧号/字段，用 tshark 自动核对引用是否存在且字段匹配。（D19-new-003）
- **事实 4：** 包含加密流量（不可解密）样本，评估是否诚实说明边界。（D19-new-003）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-new-003）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-new-003）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D19-new-003）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-new-003）
- **事实 9：** 评估模型/工具对 pcap 异常（重传/断连/握手失败）的识别准确率：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-new-003）
- **事实 10：** 种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009）（D19-new-003）

## 问题背景与适用边界：抓包分析准确率评测——面向BLE…（D19-new-003）

D19-new-003 把「抓包分析准确率评测——面向BLE GATT的操作与验收」当作可验证工程：对象 BLE GATT/GAP 连接与通知，方法抓包分析准确率评测，预算口径种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009）。（记录 S9489-7254/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S9489-7254/2）

具体到 D19-new-003：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流。对 D19-new-003 而言，典型故障现象：写特征返回 ATT 0x0D，这是后续判定与回归的依据（S9489-7254）。具体到 D19-new-003：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms。

另一条可核验信息：日志样例：W (15320) bt: supervision timeout, reason=0x08；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D19-new-003 / S9489-7254）（补充：见「抓包分析准确率评测——面向BLE GATT的操作与验收」）。另一条可核验信息：引用帧号存在率 100%；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D19-new-003 / S9489-7254）。示例值核对行（D19-new-003 / S9489-7254）：17 B、CRC16=0xA9C1、-69 dBm、退避 16 s、token 1409/489、费用 USD 0.001009。

如果 Bluetooth SIG 规范页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「抓包分析准确率评测——面向BLE GATT的操作与验收」）。（记录 S9489-7254/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S9489-7254/4）

具体到 D19-new-003：自动核对帧号/字段并人工复核。执行抓包分析准确率评测时注意：指标：异常识别准确率/召回率、帧号引用正确率、误报率。（D19-new-003）；最终由 D19-new-003 的清单核验（S9489-7254）。对 D19-new-003 的验收而言，包含加密流量（不可解密）样本，评估是否诚实说明边界。（D19-new-003）；核对通过后登记 S9489-7254。记录 D19-new-003/S9489-7254 的示例参数：17 B 帧、0xA9C1 校验、-69 dBm、16 s 退避、1409/489 token（USD 0.001009）。

「抓包分析准确率评测——面向BLE GATT的操作与验收」是 D19-new-003 的核心记录：对象 BLE GATT/GAP 连接与通知，方法抓包分析准确率评测，所有数值均标注来源/测试条件，种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009）。（记录 S9489-7254/5） 本页 S9489-7254 复算样例：0xA9C1（CRC16）、17 B 载荷、-69 dBm、16 s、1409/489 token、USD 0.001009，记录于 D19-new-003。完成后把本页 D19-new-003 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S9489-7254/6）

在 D19-new-003 的核查（编号 S9489-7254）中，BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-new-003）。面向 BLE GATT/GAP 连接与通知的交叉验证：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms（补充：见「抓包分析准确率评测——面向BLE GATT的操作与验收」）。（D19-new-003），与 S9489-7254 对应的日志/抓包时间窗一并归档（D19-new-003）。现场记录要点：种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009）（D19-new-003）；填写时附上 D19-new-003 与编号 S9489-7254。

## 交付要点（8 条）（D19-new-003）

1. **范围与完成定义。** 处理「抓包分析准确率评测——面向BLE GATT的操作与验收」时先固定完成定义：以 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` 复跑并满足「引用帧号存在率 100%」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D19-new-003：对象 BLE GATT/GAP 连接与通知，方法抓包分析准确率评测，验收命令 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 eval-pcap-accuracy，来源锚点 Bluetooth SIG 规范页，算例/预算种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-new-003：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-new-003：先执行 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D19-new-003）：引用帧号存在率 100%；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D19-new-003）：模型编造帧号/字段；次级风险加密流量声称看到明文。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D19-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D19-new-003）：下次重跑 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D19-new-003）

以下命令按 BLE GATT/GAP 连接与通知与抓包分析准确率评测的路径改写后执行，输出与版本需保存到证据目录（记录 D19-new-003）。

```bash
python3 tools/pcap_eval.py --suite pcaps/eval --answers answers.json
tshark -r sample.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number
capinfos sample.pcap
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009）
sha256sum evidence_D19-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-new-003）

```json
{
  "topic": "eval-pcap-accuracy",
  "domain": "ble-gatt",
  "steps": [
    "准备标注 pcap 集与答案键。",
    "运行分析并解析引用帧号。"
  ],
  "checks": [
    "引用帧号存在率 100%",
    "准确率/召回率达标",
    "加密边界正确"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D19-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「抓包分析准确率评测——面向BLE GATT的操作与验…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「抓包分析准确率评测——面向BLE GATT的操作与验…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「抓包分析准确率评测——面向BLE GATT的操作与验…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「抓包分析准确率评测——面向BLE GATT的操作与验…」核对：引用帧号存在率 100% | 是否满足「引用帧号存在率 100%」 | 命令 `python3 tools/pcap_eval.py --suite pcaps… | 通过 / 需复核（D19-new-003） |
| 检查维度 5 | 「抓包分析准确率评测——面向BLE GATT的操作与验…」核对：准确率/召回率达标 | 是否满足「准确率/召回率达标」 | 命令 `python3 tools/pcap_eval.py --suite pcaps… | 通过 / 需复核（D19-new-003） |

## 资源与成本口径（D19-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1409 token / 输出约 489 token | 按示例单价折算 USD 0.001009；种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 17 B，CRC16=0xA9C1 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D19-new-003）

- **误区 1：** 把「模型编造帧号/字段」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-new-003）。纠正：加密流量声称看到明文（记录 D19-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D19-new-003）。纠正：只评结论不评引用（记录 D19-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖加密流量声称看到明文，必须保留失败输出与 diff（D19-new-003）。纠正：样本单一（记录 D19-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9489 示例：帧长 17 B、CRC16=0xA9C1、RSSI -69 dBm、退避 16 s、输入约 1409 token/输出约 489 token（示例单价折算 USD 0.001009） 仅作口径说明，上板需仪器与环境记录（D19-new-003）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D19-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-new-003）。纠正：CCCD 没有写入或写入了错误句柄（记录 D19-new-003）。

## 验收核对表（D19-new-003）

- [ ] 引用帧号存在率 100%（D19-new-003）
- [ ] 准确率/召回率达标（D19-new-003）
- [ ] 加密边界正确（D19-new-003）
- [ ] 误报有归因（D19-new-003）
- [ ] 连接保持 10 min 无断开（D19-new-003）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D19-new-003）
- [ ] 已保存 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` 的原始输出、退出码与版本/日期（2026-12-16…（D19-new-003）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D19-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-new-003）

## 参考与互链（D19-new-003）

- 配套深化页：[r05-deepen-003-eval-pcap-accuracy-weaknet-stress.md](r05-deepen-003-eval-pcap-accuracy-weaknet-stress.md)
- 同模块关联：[r05-009-eval-labeling.md](r05-009-eval-labeling.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与核验日期（D19-new-003）

以下来源用于「抓包分析准确率评测——面向BLE GATT的操作与验收」 口径核对（记录 D19-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-003）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-003）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-003）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-003）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-003）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测](./r05-002-eval-wireless-agent.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：修复成功率评测（LoRaWAN）](./r05-004-eval-fix-success.md)
