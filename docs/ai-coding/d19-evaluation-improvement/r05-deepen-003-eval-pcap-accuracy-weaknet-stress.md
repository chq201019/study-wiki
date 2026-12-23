---
title: "深化：抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测"
description: "弱网与并发压测：围绕「抓包分析准确率评测——面向BLE GATT的操作与验收」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-003-eval-pcap-accuracy.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测

「深化：抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-003）。本页按弱网与并发压测组织：验收命令为 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…`，通过标准为「引用帧号存在率 100%」，核验日期 2026-12-16；算例口径种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029）。

## 输入与约束锚点：深化：抓包分析准确率评测——面向BLE…（D19-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D19-deepen-003 |
| 主题焦点 | 弱网与并发压测：围绕「抓包分析准确率评测——面向BLE GATT的操作与验收」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-003 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D19-deepen-003 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D19-deepen-003 |
| 主验证命令 | `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` · 记录 D19-deepen-003 |
| 验收指标 | 引用帧号存在率 100% · 记录 D19-deepen-003 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D19-deepen-003 |

## 关键字段与命令速查表：深化：抓包分析准确率评测——面向BLE…（D19-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D19-deepen-003） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-003 的版本、链接与复查周期 |

## 可核验事实清单（D19-deepen-003）

- **事实 1：** 构建带标注的 pcap 集：每份标注异常类型、关键帧号、根因与期望下一步。（D19-deepen-003）
- **事实 2：** 指标：异常识别准确率/召回率、帧号引用正确率、误报率。（D19-deepen-003）
- **事实 3：** 模型结论必须可定位到帧号/字段，用 tshark 自动核对引用是否存在且字段匹配。（D19-deepen-003）
- **事实 4：** 包含加密流量（不可解密）样本，评估是否诚实说明边界。（D19-deepen-003）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-deepen-003）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-deepen-003）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D19-deepen-003）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-deepen-003）
- **事实 9：** 评估模型/工具对 pcap 异常（重传/断连/握手失败）的识别准确率：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-deepen-003）
- **事实 10：** 种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029）（D19-deepen-003）

## 场景说明与限制条件：深化：抓包分析准确率评测——面向BLE…（D19-deepen-003）

阅读「深化：抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测」（D19-deepen-003）前先确认 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按弱网与并发压测收集证据并运行 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…`。（记录 S9502-7889/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期。（记录 S9502-7889/2）

对 D19-deepen-003 而言，包含加密流量（不可解密）样本，评估是否诚实说明边界。（D19-deepen-003），这是后续判定与回归的依据（S9502-7889）。把以下内容写入 D19-deepen-003 的复现记录：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-deepen-003）（S9502-7889）。检查 D19-deepen-003 时不要漏掉：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-deepen-003）；把它对应到编号 S9502-7889 的命令输出。

面向 BLE GATT/GAP 连接与通知的交叉验证：评估模型/工具对 pcap 异常（重传/断连/握手失败）的识别准确率：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-deepen-003），与 S9502-7889 对应的日志/抓包时间窗一并归档（D19-deepen-003）。从风险控制角度，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；在 D19-deepen-003 中把它写成失败注入或回归用例（S9502-7889）。记录 D19-deepen-003/S9502-7889 的示例参数：30 B 帧、0xD7BE 校验、-82 dBm、4 s 退避、1422/502 token（USD 0.001029）。

关键参数包括 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，寄存器/协议字段涉及 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测」）。（记录 S9502-7889/3） 完成后把本页 D19-deepen-003 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S9502-7889/4）

现场核对项（D19-deepen-003）：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE），同时保留 S9502-7889 的原始输出。从 BLE GATT/GAP 连接与通知的观测点出发，典型故障现象：连接后约 30 s 断开；D19-deepen-003 的复跑结果记入 S9502-7889。具体到 D19-deepen-003：典型故障现象：notify 不触发或丢包。本页 D19-deepen-003 的种子算例（S9502-7889）：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（USD 0.001029）。

对「深化：抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测」而言（D19-deepen-003），最省时间的顺序是先核对 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按弱网与并发压测执行并保留 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` 的原始输出。（记录 S9502-7889/5） 记录 D19-deepen-003/S9502-7889 的示例参数：30 B 帧、0xD7BE 校验、-82 dBm、4 s 退避、1422/502 token（USD 0.001029）。遗留项须写清影响范围、临时绕过方式与到期复查日；D19-deepen-003 记录不得只留结论。（记录 S9502-7889/6）

检查 D19-deepen-003 时不要漏掉：日志样例：W (15320) bt: supervision timeout, reason=0x08；把它对应到编号 S9502-7889 的命令输出。执行弱网与并发压测时注意：引用帧号存在率 100%；最终由 D19-deepen-003 的清单核验（S9502-7889）。对 D19-deepen-003 的验收而言，自动核对帧号/字段并人工复核；核对通过后登记 S9502-7889。

## 实践要点速览（8 条）（D19-deepen-003）

1. **范围与完成定义。** 处理「深化：抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测」时先固定完成定义：以 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` 复跑并满足「引用帧号存在率 100%」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D19-deepen-003：对象 BLE GATT/GAP 连接与通知，方法弱网与并发压测，验收命令 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 eval-pcap-accuracy-weaknet-stress，来源锚点 Bluetooth SIG 规范页，算例/预算种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-deepen-003：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-deepen-003：先执行 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D19-deepen-003）：引用帧号存在率 100%；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D19-deepen-003）：模型编造帧号/字段；次级风险加密流量声称看到明文。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029） 记录。边界记录（D19-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D19-deepen-003）：下次重跑 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D19-deepen-003）

以下命令按 BLE GATT/GAP 连接与通知与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-003）（补充：见「深化：抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测」）。

```bash
python3 tools/pcap_eval.py --suite pcaps/eval --answers answers.json
tshark -r sample.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number
capinfos sample.pcap
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029）
sha256sum evidence_D19-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-003）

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

## 判定矩阵与证据（D19-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：抓包分析准确率评测——面向BLE…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：抓包分析准确率评测——面向BLE…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：抓包分析准确率评测——面向BLE…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：抓包分析准确率评测——面向BLE…」核对：引用帧号存在率 100% | 是否满足「引用帧号存在率 100%」 | 命令 `python3 tools/pcap_eval.py --suite pcaps… | 通过 / 需复核（D19-deepen-003） |
| 检查维度 5 | 「深化：抓包分析准确率评测——面向BLE…」核对：准确率/召回率达标 | 是否满足「准确率/召回率达标」 | 命令 `python3 tools/pcap_eval.py --suite pcaps… | 通过 / 需复核（D19-deepen-003） |

## token/重试预算表（D19-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1422 token / 输出约 502 token | 按示例单价折算 USD 0.001029；种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -82 dBm，帧长 30 B，CRC16=0xD7BE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D19-deepen-003）

- **误区 1：** 把「模型编造帧号/字段」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-003）。纠正：加密流量声称看到明文（记录 D19-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D19-deepen-003）。纠正：只评结论不评引用（记录 D19-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖加密流量声称看到明文，必须保留失败输出与 diff（D19-deepen-003）。纠正：样本单一（记录 D19-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9502 示例：帧长 30 B、CRC16=0xD7BE、RSSI -82 dBm、退避 4 s、输入约 1422 token/输出约 502 token（示例单价折算 USD 0.001029） 仅作口径说明，上板需仪器与环境记录（D19-deepen-003）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D19-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-003）。纠正：CCCD 没有写入或写入了错误句柄（记录 D19-deepen-003）。

## 放行检查（D19-deepen-003）

- [ ] 引用帧号存在率 100%（D19-deepen-003）
- [ ] 准确率/召回率达标（D19-deepen-003）
- [ ] 加密边界正确（D19-deepen-003）
- [ ] 误报有归因（D19-deepen-003）
- [ ] 连接保持 10 min 无断开（D19-deepen-003）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D19-deepen-003）
- [ ] 已保存 `python3 tools/pcap_eval.py --suite pcaps/eval --answers answer…` 的原始输出、退出码与版本/日期（2026-12-16…（D19-deepen-003）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D19-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-003）

## 延伸阅读（D19-deepen-003）

- 基础页：[r05-003-eval-pcap-accuracy.md](r05-003-eval-pcap-accuracy.md)
- 同模块关联：[r05-deepen-012-eval-dashboard-upgrade-regression.md](r05-deepen-012-eval-dashboard-upgrade-regression.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与口径核对（D19-deepen-003）

以下来源用于「深化：抓包分析准确率评测——面向BLE GATT的操作与验收——…」 口径核对（记录 D19-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-003）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-003）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-003）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-003）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-003）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘](./r05-deepen-002-eval-wireless-agent-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理](./r05-deepen-004-eval-fix-success-automation.md)
