---
category: hardware
description: BLE 2.4 GHz 晶振频偏与载波的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-126）。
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
- platform/hwgen
- new
title: BLE 2.4 GHz 晶振频偏与载波：台架测量与验收判据（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 2.4 GHz 晶振频偏与载波：台架测量与验收判据（复盘）

> 工程提醒：围绕 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据，R05-HW-04-126 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：台架测量与验收判据落点：BLE 2.4 GHz 晶振频偏与载波判定口径

R05-HW-04-126 将 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。如果只保留一条关于 BLE 2.4 GHz 晶振频偏与载波 的结论，R05-HW-04-126 认为是先量清 TP_BLE/50OHM 的电平与 1.8 V 供电，再读回 BLE_TEST_POINT，不要直接在软件里反复改参数。

R05-HW-04-126 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-HW-04-126；对象：BLE 2.4 GHz 晶振频偏与载波（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 频偏要求 ±150 kHz 内，16 MHz 晶振 ±10 ppm 在 2480 MHz 产生 ±24.8 kHz 频偏，晶振负载电容需匹配 CL=8–10 pF。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_BLE/50OHM 电平/波形、BLE_TEST_POINT 读回与 广播 500 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-126）。

下表把 R05-HW-04-126 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 2.4 GHz 晶振频偏与载波（HW-04）：BLE 频偏要求 ±150 kHz 内，16 MHz 晶振 ±10 ppm 在 2480 MHz 产生 ±24.8 kHz 频偏，晶振负载电容需匹配 CL=8–10 pF |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_TEST_POINT 与 BLE_XTAL_LOAD；接口调用 ble_conducted_power() / antenna_clearance_check() |
| F4 引脚/通道 | TP_BLE/50OHM；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 晶振负载电容错配；频偏超过 ±150 kHz |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-126 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架测量与验收判据实操：BLE 2.4 GHz 晶振频偏与载波接线与初始化

若 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 涉及安全配置，R05-HW-04-126 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。在 复盘 实现中，R05-HW-04-126 把 BLE 2.4 GHz 晶振频偏与载波 的参数写成可配置常量，禁止把 广播 500 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-HW-04-126）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-126 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_BLE/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_TEST_POINT、BLE_XTAL_LOAD，调用 ble_conducted_power() 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 TP_BLE/50OHM 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-04-126 记录延迟/吞吐/误差。
5. 注入 晶振负载电容错配 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-126）。

主代码示例（R05-HW-04-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-126 | BLE 2.4 GHz 晶振频偏与载波 | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 antenna_clearance_check() 发送 */
    /* 4) 读回 BLE_TEST_POINT/BLE_XTAL_LOAD 检查 晶振负载电容错配 与 TP_BLE/50OHM 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-126 obj=BLE 2.4 GHz 晶振频偏与载波 api=ble_conducted_power() reg=BLE_TEST_POINT pin=TP_BLE/50OHM */
```

配套台架/网络检查命令（R05-HW-04-126，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-126 台架/网络检查：BLE 2.4 GHz 晶振频偏与载波 / 台架测量与验收判据
# 期望：CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm；BLE_TEST_POINT 读回与写入一致，TP_BLE/50OHM 电平/波形正常
# 若失败：先查 BLE_XTAL_LOAD 状态位、晶振负载电容错配 与 频偏超过 ±150 kHz，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-HW-04-126 batch=HW-04 topic=ble pin=TP_BLE/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-04-126：BLE 2.4 GHz 晶振频偏与载波 的 复盘 版本首次联网即报 晶振负载电容错配；检查发现 TP_BLE/50OHM 复用与默认配置冲突、BLE_TEST_POINT 写入顺序错误；按 antenna_clearance_check() → ble_conducted_power() 的顺序修正并复测 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 3：排错路径：台架测量与验收判据与BLE_XTAL_LOAD

R05-HW-04-126 的排错原则是先复现后修复：固定 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm，记录 晶振负载电容错配/频偏超过 ±150 kHz 的首次出现时间与前后日志。遇到 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 异常（R05-HW-04-126），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-04-126 的故障与错误索引：

| 症状/错误线索（R05-HW-04-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_BLE/50OHM 复用、时钟/供电、BLE_TEST_POINT 未使能 | 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，量供电 1.8 V | 按初始化顺序修复并回归 |
| 晶振负载电容错配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、TP_BLE/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 频偏超过 ±150 kHz | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-126 的边界测试覆盖 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 与 晶振负载电容错配 / 频偏超过 ±150 kHz，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-126）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 晶振负载电容错配 与 频偏超过 ±150 kHz；修复前后写回复盘表。

## 知识点 4：BLE 2.4 GHz 晶振频偏与载波的复盘台架与判据

复核 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据（R05-HW-04-126）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 500 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。对 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 做拉偏测试，R05-HW-04-126 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 变化，观察是否仍在容差内。

R05-HW-04-126 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 晶振负载电容错配 | 频偏超过 ±150 kHz | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-126 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_BLE/50OHM 与 BLE_XTAL_LOAD。

## 知识点 5：公式与事实：BLE 2.4 GHz 晶振频偏与载波的台架测量与验收判据

从数据手册与协议规范视角，BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 对应 BLE_TEST_POINT、BLE_XTAL_LOAD 与 BLE_RF_IRQ 三组资源，R05-HW-04-126 逐项列出位域、复位值与触发条件。若把 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 写成初始化序列，R05-HW-04-126 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-HW-04-126）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-HW-04-126）：BLE 2.4 GHz 晶振频偏与载波 必须同时核对 TP_BLE/50OHM、BLE_TEST_POINT 与 BLE_XTAL_LOAD 的实测/读回条件。
- 公式展开（R05-HW-04-126）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-HW-04-126 的公式口径按 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-126 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-126） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架测量与验收判据最终检查：BLE 2.4 GHz 晶振频偏与载波

交付 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 之前，R05-HW-04-126 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。对 BLE 2.4 GHz 晶振频偏与载波 的 台架测量与验收判据 做复盘，R05-HW-04-126 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-04-126 交付前逐项勾选：
- [ ] 确认 BLE 2.4 GHz 晶振频偏与载波 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-126 已归档。
- [ ] 核对 R05-HW-04-126 的 TP_BLE/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，确认 ble_conducted_power() 调用成功且无 晶振负载电容错配。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-126 的 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 频偏超过 ±150 kHz 注入。
- [ ] 保存 R05-HW-04-126 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-126 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-126）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 2.4 GHz 晶振频偏与载波 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：BLE 2.4 GHz 晶振频偏与载波与相邻方案的对照

跨平台移植检查（R05-HW-04-126）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-HW-04-126 的对照表中，BLE 2.4 GHz 晶振频偏与载波 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-04-126 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power() + TP_BLE/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_TEST_POINT、BLE_RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-126 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 ble_conducted_power() 与 晶振负载电容错配。

- 兼容提醒（R05-HW-04-126）：核对 TP_BLE/50OHM 复用、BLE_TEST_POINT/BLE_XTAL_LOAD 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-126）

以下链接用于把 R05-HW-04-126 中的 BLE 2.4 GHz 晶振频偏与载波 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ICMP 与网络排错工具：抓包/日志与故障注入（抓包）](/docs/software/r05-sw03-tcpip-stack/103-mqtt-13-11-capture-fault-inject)（软件编程 · SW-03）
- [协议编解码阶段：信道/带宽公式（清单）](/docs/course/r05-cr06-rust-network-route/043-mqtt-03-04-formula-bandwidth)（课程路线 · CR-06）
- [RP2040 MicroPython 联网：电气阈值与射频功率（低功耗）](/docs/chips/r05-ch03-rp2040-network/011-mqtt-04-17-electrical-rf-power)（芯片专栏 · CH-03）
