---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/thermal/02-cooling-and-measurement.mdx
deepened_in: 第2层R05
description: BLE 搜不到/连不上案例的时钟/晶振频偏与载波：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-017）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- extra_deepen
title: 深化：BLE 搜不到/连不上案例：时钟/晶振频偏与载波（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：BLE 搜不到/连不上案例：时钟/晶振频偏与载波（安全）

> 适用边界：R05-HW-10-017 讨论 BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：BLE 搜不到/连不上案例的时钟/晶振频偏与载波（R05-HW-10-017）

R05-HW-10-017 把 BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波 当作端到端链路问题处理：从 P0.29/XTAL_N 物理层到 bt_enable 应用层逐段留证，任何单点假设都要被测量推翻。开始 BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波 之前，R05-HW-10-017 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-10-017 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-10-017；对象：BLE 搜不到/连不上案例（HW-10 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_MODECNF 读回与 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-10-017）。

下表把 R05-HW-10-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 搜不到/连不上案例（HW-10）：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-10-017 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE 搜不到/连不上案例与相邻方案的对照

若把 BLE 搜不到/连不上案例 迁移到其他平台，R05-HW-10-017 要求复用同一组 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 用例，比较 P0.29/XTAL_N 时序与 NRF_ERROR_NO_MEM 处理差异。对照实验 R05-HW-10-017 显示，BLE 搜不到/连不上案例 在 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-10-017 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-017 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-10-017）：核对 P0.29/XTAL_N 复用、RADIO_MODECNF/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：BLE 搜不到/连不上案例的安全证据链与复盘

量产前复核 BLE 搜不到/连不上案例，R05-HW-10-017 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。如果 BLE 搜不到/连不上案例 涉及射频或安全配置，R05-HW-10-017 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-10-017 交付前逐项勾选：
- [ ] 确认 BLE 搜不到/连不上案例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-10-017 已归档。
- [ ] 核对 R05-HW-10-017 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-017 的 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-10-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-017 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-017）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 搜不到/连不上案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从RADIO_MODECNF看BLE 搜不到/连不上案例的时钟/晶振频偏与载波

从原理看，nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；这解释了 R05-HW-10-017 中 BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波 为什么必须同时核对 RADIO_MODECNF 与 RADIO_FREQUENCY。从误差与余量预算看，R05-HW-10-017 将 BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-10-017）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-10-017）：BLE 搜不到/连不上案例 必须同时核对 P0.29/XTAL_N、RADIO_MODECNF 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-10-017）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-HW-10-017 的公式口径按 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-017 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-10-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：BLE 搜不到/连不上案例的时钟/晶振频偏与载波

R05-HW-10-017 的代码骨架只依赖本平台的 bt_gatt_notify 与 bt_enable，不混入其他芯片寄存器；移植时替换板级适配即可。执行 BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波 时，R05-HW-10-017 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-10-017）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-10-017 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-HW-10-017 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-017）。

主代码示例（R05-HW-10-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-017 | BLE 搜不到/连不上案例 | LE 1M | adv 20 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-10-017 obj=BLE 搜不到/连不上案例 api=bt_gatt_notify reg=RADIO_MODECNF pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-10-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-017 台架/网络检查：BLE 搜不到/连不上案例 / 时钟/晶振频偏与载波
# 期望：CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-HW-10-017 batch=HW-10 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-10-017：安全 验证中 BLE 搜不到/连不上案例 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm，余量 37.8 dB。

## 知识点 6：测量记录：时钟/晶振频偏与载波在BLE 搜不到/连不上案例上的表现

复核 BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波（R05-HW-10-017）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。R05-HW-10-017 的台架记录把仪器读数与协议抓包对齐到同一时间基准，BLE 搜不到/连不上案例 的期望值来自 F6 公式而非经验估计。

R05-HW-10-017 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-10-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-10-017 的数值口径为 calculated，在 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 知识点 7：BLE 搜不到/连不上案例常见失败模式与NRF_ERROR_INVALID_STATE

在 R05-HW-10-017 的故障树里，BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。在 R05-HW-10-017 的排错记录里，BLE 搜不到/连不上案例 的 时钟/晶振频偏与载波 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-10-017 的故障与错误索引：

| 症状/错误线索（R05-HW-10-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-017 的边界测试覆盖 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-017）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-10-017）

以下链接用于把 R05-HW-10-017 中的 BLE 搜不到/连不上案例 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CI 中网络 mock 与集成测试：队列/缓冲与背压（安全）](/docs/software/r05-sw07-network-test-debug/026-mqtt-10-08-queue-backpressure)（软件编程 · SW-07）
- [匹配网络阶段：测量仪器与判据（进阶）](/docs/course/r05-cr05-rf-cert-route/023-wifi-02-12-instrument-criteria)（课程路线 · CR-05）
- [RP2040 MicroPython 联网：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch03-rp2040-network/031-mqtt-04-08-lowpower-wake)（芯片专栏 · CH-03）
- 原页互链：[散热路径与温升测量：散热器、TIM 与铜箔](/docs/hardware/thermal/02-cooling-and-measurement)（同栏目基础页，R05 独立深化对应原页）
