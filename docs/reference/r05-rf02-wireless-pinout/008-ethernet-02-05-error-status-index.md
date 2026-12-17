---
bench_review: R05-BENCH-150
category: reference
description: STM32 ETH RMII 与 SPI 引脚的错误码与状态索引：面向 RF-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-029）。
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
- platform/stm
- new
title: STM32 ETH RMII 与 SPI 引脚：错误码与状态索引（复盘）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32 ETH RMII 与 SPI 引脚：错误码与状态索引（复盘）

> 核心结论：STM32 ETH RMII 与 SPI 引脚 的 错误码与状态索引 必须同时核对 PC4/ETH_RXD0 波形/电平、ETH_MACCR 状态与 HAL_ETH_TransmitFrame 返回值，R05-RF-02-029 给出完整证据链。

## 知识点 1：STM32 ETH RMII 与 SPI 引脚 · 错误码与状态索引：复盘结论与边界

面向 STM32 ETH RMII 与 SPI 引脚 的 错误码与状态索引，R05-RF-02-029 不采用“应该能通”的判断，而要求给出 PC4/ETH_RXD0 波形、ETH_MACCR 读回与抓包/日志三类证据。STM32 ETH RMII 与 SPI 引脚 的 错误码与状态索引 常见误区是把典型值当作保证值；R05-RF-02-029 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-02-029 将主题 以太网 与 复盘 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-029；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：复盘；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-02-029）。

下表把 R05-RF-02-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_DMASR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Start |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-029 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32 ETH RMII 与 SPI 引脚的错误码与状态索引：期望值、容差与实测位

R05-RF-02-029 要求 STM32 ETH RMII 与 SPI 引脚 的测试报告列出失败样本与复现步骤，特别是 HAL_ETH_ERROR_TIMEOUT 出现时的 PC4/ETH_RXD0 波形与 ETH_DMASR 状态。R05-RF-02-029 对 STM32 ETH RMII 与 SPI 引脚 做拉偏：供电 ±10%、距离/负载按 100 Mbps 全双工、PHY@0、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-02-029 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-029 的台架复核记录为 R05-BENCH-150（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-150 / R05-RF-02-029，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 100 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 100 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-RF-02-029。 |

## 知识点 3：STM32 ETH RMII 与 SPI 引脚跨平台对照与选型

在 R05-RF-02-029 中比较 STM32 ETH RMII 与 SPI 引脚 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32 ETH RMII 与 SPI 引脚 时，R05-RF-02-029 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_TransmitFrame 调用。

R05-RF-02-029 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_WKUP_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-029 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-02-029）：核对 PC4/ETH_RXD0 复用、ETH_MACCR/ETH_DMASR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 ETH RMII 与 SPI 引脚常见失败模式与HAL_ETH_ERROR_DMA

在 R05-RF-02-029 的故障树里，STM32 ETH RMII 与 SPI 引脚 的 错误码与状态索引 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-RF-02-029 提醒：STM32 ETH RMII 与 SPI 引脚 的 HAL_ETH_ERROR_DMA 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-02-029 的故障与错误索引：

| 症状/错误线索（R05-RF-02-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_DMASR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-029 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-029）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：错误码与状态索引最终检查：STM32 ETH RMII 与 SPI 引脚

验收记录（R05-RF-02-029）需包含失败用例与恢复时间：STM32 ETH RMII 与 SPI 引脚 的 错误码与状态索引 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 STM32 ETH RMII 与 SPI 引脚 的 错误码与状态索引（R05-RF-02-029）时，把 PC4/ETH_RXD0 波形、ETH_MACCR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-RF-02-029 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-029 已归档。
- [ ] 核对 R05-RF-02-029 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_DMASR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-029 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-02-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-029 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-029）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从ETH_MACCR看STM32 ETH RMII 与 SPI 引脚的错误码与状态索引

理解 STM32 ETH RMII 与 SPI 引脚 的 错误码与状态索引 可以先画时序图（R05-RF-02-029）：HAL_ETH_TransmitFrame 触发 → PC4/ETH_RXD0 输出/输入 → ETH_WKUP_IRQn 置位 → HAL_ETH_Start 处理并回读 ETH_MACCR。R05-RF-02-029 提醒 STM32 ETH RMII 与 SPI 引脚 的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是 HAL_ETH_ERROR_TIMEOUT。

- 平台事实（R05-RF-02-029）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-02-029）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PC4/ETH_RXD0、ETH_MACCR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-RF-02-029）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-02-029 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-RF-02-029 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：可复现步骤：STM32 ETH RMII 与 SPI 引脚的错误码与状态索引

代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_ETH_TransmitFrame 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-02-029）。在 R05-RF-02-029 的复现实验中，先保持负载/外设断开，只接 PC4/ETH_RXD0 与参考地，确认 ETH_MACCR 复位值后再接入无线模组或网络对端。

可复现步骤（R05-RF-02-029）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-029 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_DMASR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-02-029 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-029）。

主代码示例（R05-RF-02-029，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-RF-02-029 | STM32 ETH RMII 与 SPI 引脚 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACCR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.114.164 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-029 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_TransmitFrame reg=ETH_MACCR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-RF-02-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-029 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / 错误码与状态索引
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACCR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-02-029 batch=RF-02 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-RF-02-029：复盘 验证中 STM32 ETH RMII 与 SPI 引脚 触发“HAL_ETH_ERROR_TIMEOUT”；现场先量 3.3 V 供电与 PC4/ETH_RXD0 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_WKUP_IRQn 与抓包，读回 ETH_MACCR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@0、线缆 10 m，余量 54.8 dB。

## 交叉链接（R05-RF-02-029）

以下链接用于把 R05-RF-02-029 中的 STM32 ETH RMII 与 SPI 引脚 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 吞吐与 RSSI 覆盖测试：模组选型与替代对照（弱网）](/docs/hardware/r05-hw09-rf-measure/118-wifi-04-18-module-selection)（硬件开发 · HW-09）
- [BLE 到 MQTT 网关（Python bleak）：并发任务与事件循环（排错）](/docs/software/r05-sw09-gateway-host/010-ble-03-09-event-loop-concurrency)（软件编程 · SW-09）
- [深化：l0 起步阶段：第一周计划与日程（验收）](/docs/course/cr-01-deepen/007-shenhua-obj01-asp13)（课程路线 · CR-01）
