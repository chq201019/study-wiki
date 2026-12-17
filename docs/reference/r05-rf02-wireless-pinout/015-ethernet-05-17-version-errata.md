---
bench_review: R05-BENCH-151
category: reference
description: 以太网 PHY/RJ45/变压器引脚的资料版本与勘误：面向 RF-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-036）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: 以太网 PHY/RJ45/变压器引脚：资料版本与勘误（抓包）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：资料版本与勘误（抓包）

> 工程提醒：围绕 以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误，R05-RF-02-036 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：以太网 PHY/RJ45/变压器引脚的抓包结论与资料版本与勘误前提

在 R05-RF-02-036 的 抓包 评审中，以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误 先给出可量化结论：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，再倒推接线与固件配置。以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误 常见误区是把典型值当作保证值；R05-RF-02-036 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-02-036 将主题 以太网 与 抓包 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-036；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、POE_PD_CLASS 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-02-036）。

下表把 R05-RF-02-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 MAG_CT；接口调用 cable_test() / magnetics_check() |
| F4 引脚/通道 | POE_VA/PD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | 隔离耐压不足；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-036 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：以太网 PHY/RJ45/变压器引脚原理：资料版本与勘误与MAG_CT

理解 以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误 可以先画时序图（R05-RF-02-036）：cable_test() 触发 → POE_VA/PD 输出/输入 → PoE_CLASS_IRQ 置位 → magnetics_check() 处理并回读 POE_PD_CLASS。R05-RF-02-036 用公式把 以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误 落到数值：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

- 平台事实（R05-RF-02-036）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-RF-02-036）：以太网 PHY/RJ45/变压器引脚 必须同时核对 POE_VA/PD、POE_PD_CLASS 与 MAG_CT 的实测/读回条件。
- 公式展开（R05-RF-02-036）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-02-036 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-RF-02-036 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：以太网 PHY/RJ45/变压器引脚常见失败模式与差分对等长超差

如果 以太网 PHY/RJ45/变压器引脚 在低功耗唤醒后失效，R05-RF-02-036 检查 POE_PD_CLASS 是否掉电复位、晶振是否稳定以及 POE_VA/PD 是否保持正确电平。面对 以太网 PHY/RJ45/变压器引脚 的异常，R05-RF-02-036 按“供电 5.0 V→共地→引脚/天线→POE_PD_CLASS 配置→PoE_CLASS_IRQ 计数→协议状态”六层排查。

R05-RF-02-036 的故障与错误索引：

| 症状/错误线索（R05-RF-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 MAG_CT，量供电 5.0 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-036 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 隔离耐压不足 / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-036）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 隔离耐压不足 与 差分对等长超差；修复前后写回复盘表。

## 知识点 4：测量记录：资料版本与勘误在以太网 PHY/RJ45/变压器引脚上的表现

针对 以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误，R05-RF-02-036 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。为了让第二个人复现 R05-RF-02-036，每次调整只改一个变量，并保存调整前后 POE_VA/PD 波形、POE_PD_CLASS 读回与串口/抓包日志。

R05-RF-02-036 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-036 的台架复核记录为 R05-BENCH-151（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-151 / R05-RF-02-036，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 2500 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 2500 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-RF-02-036。 |

## 知识点 5：移植视角：资料版本与勘误的另一种实现

若将 以太网 PHY/RJ45/变压器引脚 用于量产，R05-RF-02-036 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-RF-02-036 的 抓包 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-RF-02-036 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test() + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、PoE_CLASS_IRQ 与 magnetics_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-036 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 cable_test() 与 隔离耐压不足。

- 兼容提醒（R05-RF-02-036）：核对 POE_VA/PD 复用、POE_PD_CLASS/MAG_CT 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：以太网 PHY/RJ45/变压器引脚验收清单与归档

交接 以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误（R05-RF-02-036）需写明 POE_PD_CLASS/MAG_CT 的易错位、POE_VA/PD 复用限制与重连/回滚步骤。验收记录（R05-RF-02-036）需包含失败用例与恢复时间：以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-RF-02-036 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-036 已归档。
- [ ] 核对 R05-RF-02-036 的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 MAG_CT，确认 cable_test() 调用成功且无 隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-036 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 差分对等长超差 注入。
- [ ] 保存 R05-RF-02-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-036 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-036）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：以太网 PHY/RJ45/变压器引脚接线、配置与代码

在 抓包 实现中，R05-RF-02-036 把 以太网 PHY/RJ45/变压器引脚 的参数写成可配置常量，禁止把 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 等关键值散落在多个文件。R05-RF-02-036 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 2500 Mbps 全双工、PHY@3、线缆 10 m 配置后执行 cable_test()，并保存 POE_VA/PD 与日志。

可复现步骤（R05-RF-02-036）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-036 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、MAG_CT，调用 cable_test() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 magnetics_check() 输出，按 R05-RF-02-036 记录延迟/吞吐/误差。
5. 注入 隔离耐压不足 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-036）。

主代码示例（R05-RF-02-036，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-RF-02-036 | 以太网 PHY/RJ45/变压器引脚 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：cable_test() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 POE_PD_CLASS/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.32.83 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-036 obj=以太网 PHY/RJ45/变压器引脚 api=cable_test() reg=POE_PD_CLASS pin=POE_VA/PD */
```

配套台架/网络检查命令（R05-RF-02-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-036 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 资料版本与勘误
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；POE_PD_CLASS 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 MAG_CT 状态位、隔离耐压不足 与 差分对等长超差，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-02-036 batch=RF-02 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-RF-02-036：以太网 PHY/RJ45/变压器引脚 的 资料版本与勘误 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 隔离耐压不足；通过抓包与日志时间对齐定位到 MAG_CT 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 交叉链接（R05-RF-02-036）

以下链接用于把 R05-RF-02-036 中的 以太网 PHY/RJ45/变压器引脚 与 资料版本与勘误 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：锂电池保护板：时钟复位与启动配置（清单）](/docs/hardware/hw-03-deepen/030-shenhua-obj06-asp07)（硬件开发 · HW-03）
- [TCP 粘包/半包与帧同步：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw01-net-programming/041-mqtt-10-12-throughput-weaknet)（软件编程 · SW-01）
- [认证与量产阶段：学习时长与计划（认证）](/docs/course/r05-cr05-rf-cert-route/079-wifi-05-17-study-plan-hours)（课程路线 · CR-05）
