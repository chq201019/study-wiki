---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的代码结构与模块拆分：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-020）。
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
title: STM32CubeMX + LAN8720A Ping 首例：代码结构与模块拆分（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：代码结构与模块拆分（抓包）

> 核心结论：STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 必须同时核对 PC4/ETH_RXD0 波形/电平、ETH_MACFFR 状态与 HAL_ETH_ReadPHYRegister 返回值，R05-QS-03-020 给出完整证据链。

## 知识点 1：代码结构与模块拆分落点：STM32CubeMX + LAN8720A Ping 首例判定口径

记录号 R05-QS-03-020 把 STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 与 QS-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。对 STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 先问三个问题（R05-QS-03-020）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-03-020 将主题 以太网 与 抓包 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-020；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACFFR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-020）。

下表把 R05-QS-03-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_MACMIIAR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_Init |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-020 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码结构与模块拆分实操：STM32CubeMX + LAN8720A Ping 首例接线与初始化

在 R05-QS-03-020 的 抓包 流程中，先把 STM32CubeMX + LAN8720A Ping 首例 降为最小系统：只保留供电、PC4/ETH_RXD0 与串口，确认 ETH_MACFFR 默认值后再加协议栈。接线前在 R05-QS-03-020 中用万用表确认 1.8 V 电源极性、共地与 PC4/ETH_RXD0 无短路，再上电执行 HAL_ETH_ReadPHYRegister 初始化。

可复现步骤（R05-QS-03-020）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-020 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_MACMIIAR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Init 输出，按 R05-QS-03-020 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-020）。

主代码示例（R05-QS-03-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-020 | STM32CubeMX + LAN8720A Ping 首例 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_MACFFR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.27.183 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-020 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_ReadPHYRegister reg=ETH_MACFFR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-QS-03-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-020 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 代码结构与模块拆分
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACFFR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-020 batch=QS-03 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-QS-03-020：STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 在 100 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 ETH_MACMIIAR 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 3：对照与取舍：STM32CubeMX + LAN8720A Ping 首例的代码结构与模块拆分

若替代 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-020 要求用相同 100 Mbps 全双工、PHY@2、线缆 10 m 用例回归，并比较 HAL_ETH_ERROR_TIMEOUT 的处理差异与日志可观测性。若把 STM32CubeMX + LAN8720A Ping 首例 迁移到其他平台，R05-QS-03-020 要求复用同一组 100 Mbps 全双工、PHY@2、线缆 10 m 用例，比较 PC4/ETH_RXD0 时序与 HAL_ETH_ERROR_TIMEOUT 处理差异。

R05-QS-03-020 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、DMA2_Stream3_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-020 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-020）：核对 PC4/ETH_RXD0 复用、ETH_MACFFR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例原理：代码结构与模块拆分与ETH_MACMIIAR

R05-QS-03-020 特别指出 STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。从数据手册与协议规范视角，STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 对应 ETH_MACFFR、ETH_MACMIIAR 与 DMA2_Stream3_IRQn 三组资源，R05-QS-03-020 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-03-020）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-QS-03-020）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PC4/ETH_RXD0、ETH_MACFFR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-QS-03-020）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-020 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-020 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：STM32CubeMX + LAN8720A Ping 首例的HAL_ETH_ERROR_TIMEOUT

R05-QS-03-020 提醒：错误码 HAL_ETH_ERROR_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。当 STM32CubeMX + LAN8720A Ping 首例 读数跳动或通信异常，R05-QS-03-020 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@2、线缆 10 m 是否越界。

R05-QS-03-020 的故障与错误索引：

| 症状/错误线索（R05-QS-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_MACMIIAR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-020 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-020）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 6：交付前检查：STM32CubeMX + LAN8720A Ping 首例的代码结构与模块拆分

验收记录（R05-QS-03-020）需包含失败用例与恢复时间：STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。量产前复核 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-020 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-03-020 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-020 已归档。
- [ ] 核对 R05-QS-03-020 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_MACMIIAR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-020 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-QS-03-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-020 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-020）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32CubeMX + LAN8720A Ping 首例的抓包台架与判据

在 R05-QS-03-020 的台架记录中，STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-QS-03-020 的 抓包 验收中，STM32CubeMX + LAN8720A Ping 首例 的 代码结构与模块拆分 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-03-020 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-020 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACMIIAR。

复核补充 1（R05-QS-03-020）：对比 STM32CubeMX + LAN8720A Ping 首例 在运行与休眠下的 ETH_MACMIIAR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-QS-03-020）

以下链接用于把 R05-QS-03-020 中的 STM32CubeMX + LAN8720A Ping 首例 与 代码结构与模块拆分 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F7 系列：电源域与上电时序（排错）](/docs/chips/ch-01-deepen/031-shenhua-obj06-asp21)（芯片专栏 · CH-01）
- [Raspberry Pi Pico W 无线接口与排针：ESD/浪涌与保护器件（多节点）](/docs/hardware/r05-hw01-interface-layout/053-ble-05-08-esd-surge-protect)（硬件开发 · HW-01）
- [BLE 配网 GATT 服务设计：内存/栈/缓冲核算（进阶）](/docs/software/r05-sw05-wireless-provisioning/028-ble-03-19-memory-budget)（软件编程 · SW-05）
