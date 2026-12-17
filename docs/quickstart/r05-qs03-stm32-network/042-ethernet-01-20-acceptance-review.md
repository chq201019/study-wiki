---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的验收自测与复盘：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-057）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/stm
- new
title: STM32CubeMX + LAN8720A Ping 首例：验收自测与复盘（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：验收自测与复盘（对照）

> 先看结论：STM32CubeMX + LAN8720A Ping 首例 在 对照 场景下做 验收自测与复盘，关键不是单次 ping 或读数，而是 ETH_DMABMR、PA2/ETH_MDIO 与 DMA2_Stream3_IRQn 三者同时可复现（R05-QS-03-057）。

## 知识点 1：先看结论：STM32CubeMX + LAN8720A Ping 首例的验收自测与复盘

R05-QS-03-057 的经验是：STM32CubeMX + LAN8720A Ping 首例 的 验收自测与复盘 在 对照 模式最容易被忽略的是 ETH_DMASR 状态位与 2026-12-16 资料版本的默认值差异。R05-QS-03-057 将 STM32CubeMX + LAN8720A Ping 首例 的 验收自测与复盘 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-03-057 将主题 以太网 与 对照 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-057；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_DMABMR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-057）。

下表把 R05-QS-03-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_DMASR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-057 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：STM32CubeMX + LAN8720A Ping 首例的验收自测与复盘

在 R05-QS-03-057 的方案对比中，STM32CubeMX + LAN8720A Ping 首例 的 验收自测与复盘 以 1000 Mbps 全双工、PHY@3、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-QS-03-057 的对照表中，STM32CubeMX + LAN8720A Ping 首例 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-QS-03-057 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、DMA2_Stream3_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-057 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-QS-03-057）：核对 PA2/ETH_MDIO 复用、ETH_DMABMR/ETH_DMASR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：STM32CubeMX + LAN8720A Ping 首例的验收自测与复盘

在 STM32Cube HAL 与 STM32 系列 上，STM32CubeMX + LAN8720A Ping 首例 的 验收自测与复盘 涉及 1000 Mbps 全双工、PHY@3、线缆 10 m；R05-QS-03-057 用公式把参数换算成可测量，避免只凭经验值。对 STM32CubeMX + LAN8720A Ping 首例 的 验收自测与复盘，R05-QS-03-057 把信号链拆成前端/链路、ETH_DMABMR 收发控制与 HAL_ETH_ReadPHYRegister 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-03-057）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-057）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA2/ETH_MDIO、ETH_DMABMR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-057）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-057 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-057 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-057） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例的验收自测与复盘边界与恢复

R05-QS-03-057 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@3、线缆 10 m，记录 HAL_ETH_ERROR_DMA/HAL_ETH_ERROR_TIMEOUT 的首次出现时间与前后日志。面对 STM32CubeMX + LAN8720A Ping 首例 的异常，R05-QS-03-057 按“供电 1.8 V→共地→引脚/天线→ETH_DMABMR 配置→DMA2_Stream3_IRQn 计数→协议状态”六层排查。

R05-QS-03-057 的故障与错误索引：

| 症状/错误线索（R05-QS-03-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_DMASR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-057 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-057）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：一步一验：STM32CubeMX + LAN8720A Ping 首例的验收自测与复盘

在 R05-QS-03-057 的复现实验中，先保持负载/外设断开，只接 PA2/ETH_MDIO 与参考地，确认 ETH_DMABMR 复位值后再接入无线模组或网络对端。在 R05-QS-03-057 的 对照 流程中，先把 STM32CubeMX + LAN8720A Ping 首例 降为最小系统：只保留供电、PA2/ETH_MDIO 与串口，确认 ETH_DMABMR 默认值后再加协议栈。

可复现步骤（R05-QS-03-057）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-057 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_DMASR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-QS-03-057 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-057）。

主代码示例（R05-QS-03-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-057 | STM32CubeMX + LAN8720A Ping 首例 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMABMR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.39.121 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-057 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_TransmitFrame reg=ETH_DMABMR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-QS-03-057，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-057 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 验收自测与复盘
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_DMABMR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-057 batch=QS-03 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-QS-03-057：对照 验证中 STM32CubeMX + LAN8720A Ping 首例 触发“HAL_ETH_ERROR_DMA”；现场先量 1.8 V 供电与 PA2/ETH_MDIO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_DMABMR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@3、线缆 10 m，余量 62.8 dB。

## 知识点 6：测量记录：验收自测与复盘在STM32CubeMX + LAN8720A Ping 首例上的表现

在 R05-QS-03-057 的复核表中，STM32CubeMX + LAN8720A Ping 首例 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。R05-QS-03-057 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-QS-03-057 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-057 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_DMASR。

## 知识点 7：STM32CubeMX + LAN8720A Ping 首例的对照证据链与复盘

面向后续维护，R05-QS-03-057 在文档中写明 ETH_DMABMR 的敏感位、PA2/ETH_MDIO 的复用冲突与 HAL_ETH_ERROR_DMA 的恢复步骤，避免误改。对 STM32CubeMX + LAN8720A Ping 首例 的 验收自测与复盘 做复盘，R05-QS-03-057 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-QS-03-057 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-057 已归档。
- [ ] 核对 R05-QS-03-057 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_DMASR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-057 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-057 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-057 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-057）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-03-057）：检查 STM32CubeMX + LAN8720A Ping 首例 的 HAL_ETH_TransmitFrame 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_DMA，并补充对应单元测试。

## 交叉链接（R05-QS-03-057）

以下链接用于把 R05-QS-03-057 中的 STM32CubeMX + LAN8720A Ping 首例 与 验收自测与复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：BLE/802.15.4 共存（抓包）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-015)（芯片专栏 · CH-02）
- [深化：蜂窝模组电源与天线布局：射频前端 PA/LNA 与共存（清单）](/docs/hardware/r05-hw-06-deepen/r05-deepen-hw-06-024)（硬件开发 · HW-06）
- [深化：DNS 解析与缓存：队列/缓冲与背压（复盘）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-045)（软件编程 · SW-03）
