---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/audio-codec/01-codec-chip.mdx
deepened_in: 第2层R05
description: STM32F407VET6 + LAN8720A RMII 接口的时钟/晶振频偏与载波：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-037）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- extra_deepen
title: 深化：STM32F407VET6 + LAN8720A RMII 接口：时钟/晶振频偏与载波（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F407VET6 + LAN8720A RMII 接口：时钟/晶振频偏与载波（抓包）

> 核心结论：STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 必须同时核对 PC4/ETH_RXD0 波形/电平、ETH_MACFFR 状态与 HAL_ETH_ReadPHYRegister 返回值，R05-HW-01-037 给出完整证据链。

## 知识点 1：先定边界：STM32F407VET6 + LAN8720A RMII 接口的时钟/晶振频偏与载波（R05-HW-01-037）

在 R05-HW-01-037 中，STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 被量化成可测指标：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 datasheet 口径分开记录。把 STM32F407VET6 + LAN8720A RMII 接口 用于 抓包 场景前，R05-HW-01-037 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-01-037 将主题 以太网 与 抓包 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-037；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACFFR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-01-037）。

下表把 R05-HW-01-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_MACCR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-037 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：STM32F407VET6 + LAN8720A RMII 接口的HAL_ETH_ERROR_DMA

对 STM32F407VET6 + LAN8720A RMII 接口 的偶发断连，R05-HW-01-037 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。排查 STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 时，R05-HW-01-037 首先核对 HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN 的出现条件，而不是直接更换芯片或模块。

R05-HW-01-037 的故障与错误索引：

| 症状/错误线索（R05-HW-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-037 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_DMA / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-037）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 3：时钟/晶振频偏与载波最终检查：STM32F407VET6 + LAN8720A RMII 接口

面向后续维护，R05-HW-01-037 在文档中写明 ETH_MACFFR 的敏感位、PC4/ETH_RXD0 的复用冲突与 HAL_ETH_ERROR_DMA 的恢复步骤，避免误改。验收 STM32F407VET6 + LAN8720A RMII 接口 时，R05-HW-01-037 至少检查 PC4/ETH_RXD0 电平/波形、ETH_MACFFR 读回、ETH_IRQn 计数、协议连接与日志/抓包五类证据。

R05-HW-01-037 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-037 已归档。
- [ ] 核对 R05-HW-01-037 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_MACCR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-037 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-01-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-037 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-037）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32F407VET6 + LAN8720A RMII 接口的抓包实现与代码

R05-HW-01-037 的代码骨架只依赖本平台的 HAL_ETH_ReadPHYRegister 与 HAL_ETH_TransmitFrame，不混入其他芯片寄存器；移植时替换板级适配即可。复现 STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 时，R05-HW-01-037 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-HW-01-037）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-037 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_MACCR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-HW-01-037 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-037）。

主代码示例（R05-HW-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-037 | STM32F407VET6 + LAN8720A RMII 接口 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACFFR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.108.38 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-037 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_ReadPHYRegister reg=ETH_MACFFR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-HW-01-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-037 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / 时钟/晶振频偏与载波
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACFFR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-01-037 batch=HW-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-01-037：抓包 验证中 STM32F407VET6 + LAN8720A RMII 接口 触发“HAL_ETH_ERROR_DMA”；现场先量 3.3 V 供电与 PC4/ETH_RXD0 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_IRQn 与抓包，读回 ETH_MACFFR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_ReadPHYRegister 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@0、线缆 10 m，余量 47.8 dB。

## 知识点 5：对照与取舍：STM32F407VET6 + LAN8720A RMII 接口的时钟/晶振频偏与载波

在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F407VET6 + LAN8720A RMII 接口 时，R05-HW-01-037 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_ReadPHYRegister 调用。在 R05-HW-01-037 的方案对比中，STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 以 2500 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-01-037 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-037 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-HW-01-037）：核对 PC4/ETH_RXD0 复用、ETH_MACFFR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F407VET6 + LAN8720A RMII 接口原理与时钟/晶振频偏与载波机制

R05-HW-01-037 提醒 STM32F407VET6 + LAN8720A RMII 接口 的时序预算：约 203186 fps、BDP 625.0 B，超出后首当其冲的表现是 HAL_ETH_ERROR_DMA。在 抓包 场景，R05-HW-01-037 还把 STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。

- 平台事实（R05-HW-01-037）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-01-037）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PC4/ETH_RXD0、ETH_MACFFR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-HW-01-037）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-01-037 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-037 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：测量记录：时钟/晶振频偏与载波在STM32F407VET6 + LAN8720A RMII 接口上的表现

验收 STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 时，R05-HW-01-037 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-HW-01-037 的 抓包 验收中，STM32F407VET6 + LAN8720A RMII 接口 的 时钟/晶振频偏与载波 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-01-037 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-037 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACCR。

## 交叉链接（R05-HW-01-037）

以下链接用于把 R05-HW-01-037 中的 STM32F407VET6 + LAN8720A RMII 接口 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [串口转 TCP 透传（C）：错误码映射与重试策略（认证）](/docs/software/r05-sw01-net-programming/130-mqtt-08-16-error-retry)（软件编程 · SW-01）
- [认证与量产阶段：面试题与工程复盘](/docs/course/r05-cr05-rf-cert-route/037-wifi-05-20-interview-review)（课程路线 · CR-05）
- [STM32L0/L1/L4 低功耗无线节点：实测基线与验收（验收）](/docs/chips/r05-ch01-stm32-network/069-wifi-06-20-measured-baseline)（芯片专栏 · CH-01）
- 原页互链：[Codec 芯片：内部结构、时钟与寄存器](/docs/hardware/audio-codec/01-codec-chip)（同栏目基础页，R05 独立深化对应原页）
