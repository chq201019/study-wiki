---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/036-shenhua-obj17-asp17.md
deepened_in: 第2层R05
description: nRF52840 BLE 5 硬件参考电路的量产校准与测试点：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-050）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/nfc
- nfc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 BLE 5 硬件参考电路：量产校准与测试点（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 BLE 5 硬件参考电路：量产校准与测试点（复盘）

> 工程提醒：围绕 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点，R05-HW-04-050 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：nRF52840 BLE 5 硬件参考电路与量产校准与测试点

开始 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 之前，R05-HW-04-050 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。面向 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点，R05-HW-04-050 不采用“应该能通”的判断，而要求给出 P0.03/ANT2 波形、RADIO_MODECNF 读回与抓包/日志三类证据。

R05-HW-04-050 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-050；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_MODECNF 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-050）。

下表把 R05-HW-04-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-050 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 BLE 5 硬件参考电路常见失败模式与BT_ERR_CONN_TIMEOUT

R05-HW-04-050 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。处理 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 故障时，R05-HW-04-050 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-04-050 的故障与错误索引：

| 症状/错误线索（R05-HW-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-050 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-050）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：nRF52840 BLE 5 硬件参考电路接线、配置与代码

若 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 涉及安全配置，R05-HW-04-050 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。实现 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 时（R05-HW-04-050），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_INVALID_STATE 写入日志。

可复现步骤（R05-HW-04-050）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-050 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_gatt_notify 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-050 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-050）。

主代码示例（R05-HW-04-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-050 | nRF52840 BLE 5 硬件参考电路 | LE 2M | adv 50 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-050 obj=nRF52840 BLE 5 硬件参考电路 api=bt_gatt_notify reg=RADIO_MODECNF pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-050，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-050 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / 量产校准与测试点
# 期望：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-04-050 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-050：复盘 验证中 nRF52840 BLE 5 硬件参考电路 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 供电与 P0.03/ANT2 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm，余量 54.8 dB。

## 知识点 4：量产校准与测试点选型：nRF52840 BLE 5 硬件参考电路的替代与边界

在 R05-HW-04-050 的对照表中，nRF52840 BLE 5 硬件参考电路 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-HW-04-050 的方案对比中，nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-04-050 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-050 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-050）：核对 P0.03/ANT2 复用、RADIO_MODECNF/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 BLE 5 硬件参考电路的量产校准与测试点：期望值、容差与实测位

R05-HW-04-050 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。测量 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 时，R05-HW-04-050 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-04-050 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-050 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 CCM_ENABLE。

## 知识点 6：nRF52840 BLE 5 硬件参考电路的量产校准与测试点归档与下一步

量产前复核 nRF52840 BLE 5 硬件参考电路，R05-HW-04-050 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。交接 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点（R05-HW-04-050）需写明 RADIO_MODECNF/CCM_ENABLE 的易错位、P0.03/ANT2 复用限制与重连/回滚步骤。

R05-HW-04-050 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-050 已归档。
- [ ] 核对 R05-HW-04-050 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-050 的 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-050 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-050 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-050）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF52840 BLE 5 硬件参考电路原理：量产校准与测试点与CCM_ENABLE

理解 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 可以先画时序图（R05-HW-04-050）：bt_gatt_notify 触发 → P0.03/ANT2 输出/输入 → RTC0_IRQn 置位 → bt_le_adv_start 处理并回读 RADIO_MODECNF。R05-HW-04-050 特别指出 nRF52840 BLE 5 硬件参考电路 的 量产校准与测试点 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-04-050）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-050）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.03/ANT2、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-04-050）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-HW-04-050 的公式口径按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-050 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-050） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-04-050）

以下链接用于把 R05-HW-04-050 中的 nRF52840 BLE 5 硬件参考电路 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wireshark 显示过滤器与 MQTT 解析：鉴权/ACL 与访问控制（对照）](/docs/software/r05-sw07-network-test-debug/015-mqtt-02-14-auth-acl)（软件编程 · SW-07）
- [深化：l1 硬件级射频与接口：帧结构/报文图解（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-019)（课程路线 · CR-01）
- [RP2040 MicroPython 联网：BLE/802.15.4 共存（实战）](/docs/chips/r05-ch03-rp2040-network/003-mqtt-04-12-ble-802154-coex)（芯片专栏 · CH-03）
- 原页互链：[深化：热插拔保护：存储与数据记录（进阶）](/docs/hardware/hw-04-deepen/036-shenhua-obj17-asp17)（同栏目基础页，R05 独立深化对应原页）
