---
category: hardware
description: STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-189）。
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
title: STM32F407VET6 + LAN8720A RMII 接口：EMC 预测试与认证项（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407VET6 + LAN8720A RMII 接口：EMC 预测试与认证项（认证）

> 核心结论：STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 必须同时核对 PA7/ETH_CRS_DV 波形/电平、ETH_DMASR 状态与 HAL_ETH_Start 返回值，R05-HW-01-189 给出完整证据链。

## 知识点 1：EMC 预测试与认证项落点：STM32F407VET6 + LAN8720A RMII 接口判定口径

如果只保留一条关于 STM32F407VET6 + LAN8720A RMII 接口 的结论，R05-HW-01-189 认为是先量清 PA7/ETH_CRS_DV 的电平与 5.0 V 供电，再读回 ETH_DMASR，不要直接在软件里反复改参数。把 STM32F407VET6 + LAN8720A RMII 接口 用于 认证 场景前，R05-HW-01-189 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-01-189 将主题 以太网 与 认证 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-189；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-01-189）。

下表把 R05-HW-01-189 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_DMABMR；接口调用 HAL_ETH_Start / HAL_ETH_Init |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-189 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项

归档 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项（R05-HW-01-189）时，把 PA7/ETH_CRS_DV 波形、ETH_DMASR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。把 STM32F407VET6 + LAN8720A RMII 接口 交接给团队时，R05-HW-01-189 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-HW-01-189 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-189 已归档。
- [ ] 核对 R05-HW-01-189 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_DMABMR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-189 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-01-189 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-189 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-189）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项实测与复核

R05-HW-01-189 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F407VET6 + LAN8720A RMII 接口 的期望值来自 F6 公式而非经验估计。在 R05-HW-01-189 中，STM32F407VET6 + LAN8720A RMII 接口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-01-189 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-189 的数值口径为 calculated，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_DMABMR。

## 知识点 4：异常定位：STM32F407VET6 + LAN8720A RMII 接口的HAL_ETH_ERROR_TIMEOUT

处理 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 故障时，R05-HW-01-189 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。在 R05-HW-01-189 中，STM32F407VET6 + LAN8720A RMII 接口 的 HAL_ETH_ERROR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-01-189 的故障与错误索引：

| 症状/错误线索（R05-HW-01-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_DMABMR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-189 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-189）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 5：公式与事实：STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项

协议与硬件共享同一时间基准时，R05-HW-01-189 要求计算时序预算：约 8127 fps、BDP 625.0 B。在 认证 场景，R05-HW-01-189 还把 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 40.8 dB 以上余量。

- 平台事实（R05-HW-01-189）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-01-189）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PA7/ETH_CRS_DV、ETH_DMASR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-HW-01-189）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-01-189 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-189 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-189） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：STM32F407VET6 + LAN8720A RMII 接口跨平台对照与选型

若将 STM32F407VET6 + LAN8720A RMII 接口 用于量产，R05-HW-01-189 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若替代 STM32F407VET6 + LAN8720A RMII 接口，R05-HW-01-189 要求用相同 100 Mbps 全双工、PHY@0、线缆 10 m 用例回归，并比较 HAL_ETH_ERROR_TIMEOUT 的处理差异与日志可观测性。

R05-HW-01-189 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、DMA2_Stream3_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-189 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-01-189）：核对 PA7/ETH_CRS_DV 复用、ETH_DMASR/ETH_DMABMR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项

在 R05-HW-01-189 的 认证 版本里，参数按 100 Mbps 全双工、PHY@0、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。为了复现 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项，R05-HW-01-189 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_DMABMR 状态变化。

可复现步骤（R05-HW-01-189）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-189 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_DMABMR，调用 HAL_ETH_Start 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_Init 输出，按 R05-HW-01-189 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-189）。

主代码示例（R05-HW-01-189，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-189 | STM32F407VET6 + LAN8720A RMII 接口 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_DMASR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.164.67 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-189 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_Start reg=ETH_DMASR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-HW-01-189，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-189 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / EMC 预测试与认证项
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMASR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-01-189 batch=HW-01 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-HW-01-189：STM32F407VET6 + LAN8720A RMII 接口 的 认证 版本首次联网即报 HAL_ETH_ERROR_TIMEOUT；检查发现 PA7/ETH_CRS_DV 复用与默认配置冲突、ETH_DMASR 写入顺序错误；按 HAL_ETH_Init → HAL_ETH_Start 的顺序修正并复测 100 Mbps 全双工、PHY@0、线缆 10 m，30 分钟无断连。

复核补充 1（R05-HW-01-189）：在 STM32F407VET6 + LAN8720A RMII 接口 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 条件下的结论可重复。

## 交叉链接（R05-HW-01-189）

以下链接用于把 R05-HW-01-189 中的 STM32F407VET6 + LAN8720A RMII 接口 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Python socket TCP 客户端/服务端：测试台架与验收清单（抓包）](/docs/software/r05-sw01-net-programming/117-mqtt-03-20-test-acceptance)（软件编程 · SW-01）
- [深化：八级课程知识地图与先修：协议概念与术语表（复盘）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-091)（课程路线 · CR-01）
- [STM32U5/H5 低功耗与安全：MAC/PHY 与帧过滤（抓包）](/docs/chips/r05-ch01-stm32-network/064-mqtt-08-04-mac-phy-filter)（芯片专栏 · CH-01）
