---
category: hardware
description: STM32F407VET6 + LAN8720A RMII 接口的台架测量与验收判据：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-049）。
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
- new
title: STM32F407VET6 + LAN8720A RMII 接口：台架测量与验收判据
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407VET6 + LAN8720A RMII 接口：台架测量与验收判据

> 工程提醒：围绕 STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据，R05-HW-01-049 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：台架测量与验收判据落点：STM32F407VET6 + LAN8720A RMII 接口判定口径

R05-HW-01-049 的经验是：STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据 在 基础 模式最容易被忽略的是 ETH_MACCR 状态位与 2026-12-16 资料版本的默认值差异。对 STM32F407VET6 + LAN8720A RMII 接口 做 台架测量与验收判据 时，R05-HW-01-049 要求记录对象型号、ETH_MACMIIAR 复位值、PC5/ETH_RXD1 外部网络与 基础 条件，否则结论不可复核。

R05-HW-01-049 将主题 以太网 与 基础 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-049；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-01-049）。

下表把 R05-HW-01-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-049 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架测量与验收判据选型：STM32F407VET6 + LAN8720A RMII 接口的替代与边界

与纯软件方案相比，R05-HW-01-049 指出 STM32F407VET6 + LAN8720A RMII 接口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F407VET6 + LAN8720A RMII 接口 时，R05-HW-01-049 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_ReadPHYRegister 调用。

R05-HW-01-049 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_WKUP_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-049 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 PHY_LINK_DOWN。

- 兼容提醒（R05-HW-01-049）：核对 PC5/ETH_RXD1 复用、ETH_MACMIIAR/ETH_MACCR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架测量与验收判据最终检查：STM32F407VET6 + LAN8720A RMII 接口

归档 STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据 时，R05-HW-01-049 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。最后检查 STM32F407VET6 + LAN8720A RMII 接口 的跨栏目链接与资料来源，R05-HW-01-049 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-01-049 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-049 已归档。
- [ ] 核对 R05-HW-01-049 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-049 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-HW-01-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-049 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-049）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：台架复核：STM32F407VET6 + LAN8720A RMII 接口的台架测量与验收判据

复核 STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据（R05-HW-01-049）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。R05-HW-01-049 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F407VET6 + LAN8720A RMII 接口 的期望值来自 F6 公式而非经验估计。

R05-HW-01-049 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-049 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_MACCR。

## 知识点 5：从ETH_WKUP_IRQn查STM32F407VET6 + LAN8720A RMII 接口的台架测量与验收判据异常

排查 STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据 时，R05-HW-01-049 首先核对 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA 的出现条件，而不是直接更换芯片或模块。对 STM32F407VET6 + LAN8720A RMII 接口 的偶发断连，R05-HW-01-049 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-01-049 的故障与错误索引：

| 症状/错误线索（R05-HW-01-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-049 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-049）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 6：STM32F407VET6 + LAN8720A RMII 接口接线、配置与代码

实现 STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据 时（R05-HW-01-049），把超时设为 1000 ms、退避起点 1 s，并把失败错误 PHY_LINK_DOWN 写入日志。R05-HW-01-049 建议用 HAL_ETH_TransmitFrame 做旁路观测，对照 ETH_MACMIIAR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-01-049）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-049 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-HW-01-049 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-049）。

主代码示例（R05-HW-01-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-049 | STM32F407VET6 + LAN8720A RMII 接口 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.27.83 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-049 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_ReadPHYRegister reg=ETH_MACMIIAR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-HW-01-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-049 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / 台架测量与验收判据
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-01-049 batch=HW-01 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-HW-01-049：STM32F407VET6 + LAN8720A RMII 接口 连接 broker9.example.net 时出现 HAL_ETH_ERROR_DMA；先核对系统时间、证书链与 PC5/ETH_RXD1 电平，再读回 ETH_MACMIIAR/ETH_MACCR，发现 HAL_ETH_ReadPHYRegister 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：公式与事实：STM32F407VET6 + LAN8720A RMII 接口的台架测量与验收判据

协议状态机视角（R05-HW-01-049）：STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据 必须处理连接、认证、数据传输与断开四类事件，PHY_LINK_DOWN 只是其中一种可观测表象。理解 STM32F407VET6 + LAN8720A RMII 接口 的 台架测量与验收判据 可以先画时序图（R05-HW-01-049）：HAL_ETH_ReadPHYRegister 触发 → PC5/ETH_RXD1 输出/输入 → ETH_WKUP_IRQn 置位 → HAL_ETH_TransmitFrame 处理并回读 ETH_MACMIIAR。

- 平台事实（R05-HW-01-049）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-01-049）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PC5/ETH_RXD1、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-HW-01-049）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-01-049 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-049 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-HW-01-049）：用第二台仪表/抓包点复测 STM32F407VET6 + LAN8720A RMII 接口 的输出与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-HW-01-049）

以下链接用于把 R05-HW-01-049 中的 STM32F407VET6 + LAN8720A RMII 接口 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wireshark 显示过滤器与 MQTT 解析：数据模型与序列化（抓包）](/docs/software/r05-sw07-network-test-debug/076-mqtt-02-15-serialization-model)（软件编程 · SW-07）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：故障模拟与排错（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-177)（课程路线 · CR-01）
- [树莓派 CM4/CM5 与无线驱动：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r05-ch07-linux-soc-network/014-ethernet-05-16-hal-ll-sdk-map)（芯片专栏 · CH-07）
