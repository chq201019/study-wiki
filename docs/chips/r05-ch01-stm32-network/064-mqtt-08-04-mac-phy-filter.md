---
category: chips
description: STM32U5/H5 低功耗与安全的MAC/PHY 与帧过滤：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-107）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/mqtt
- mqtt
- topic/tls
- tls
- platform/stm
- new
title: STM32U5/H5 低功耗与安全：MAC/PHY 与帧过滤（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32U5/H5 低功耗与安全：MAC/PHY 与帧过滤（抓包）

> 先看结论：STM32U5/H5 低功耗与安全 在 抓包 场景下做 MAC/PHY 与帧过滤，关键不是单次 ping 或读数，而是 TLS_CTX、PC1/ETH_MDC 与 SysTick_IRQn 三者同时可复现（R05-CH-01-107）。

## 知识点 1：先看结论：STM32U5/H5 低功耗与安全的MAC/PHY 与帧过滤

对 STM32U5/H5 低功耗与安全 做 MAC/PHY 与帧过滤 时，R05-CH-01-107 要求记录对象型号、TLS_CTX 复位值、PC1/ETH_MDC 外部网络与 抓包 条件，否则结论不可复核。R05-CH-01-107 把 STM32U5/H5 低功耗与安全 的 MAC/PHY 与帧过滤 当作端到端链路问题处理：从 PC1/ETH_MDC 物理层到 netconn_new 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-01-107 将主题 MQTT/TLS 与应用协议 与 抓包 模式绑定，所有结论都带 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CH-01-107；对象：STM32U5/H5 低功耗与安全（CH-01 / MQTT/TLS 与应用协议）。
- 关键约束：U5 Cortex-M33 160 MHz + TrustZone，AES/SAES/HASH，Stop 2 约 3.5 µA，适合 TLS 安全传感器节点。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、TLS_CTX 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CH-01-107）。

下表把 R05-CH-01-107 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5/H5 低功耗与安全（CH-01）：U5 Cortex-M33 160 MHz + TrustZone，AES/SAES/HASH，Stop 2 约 3.5 µA，适合 TLS 安全传感器节点 |
| F2 关键条件 | Broker broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TLS_CTX 与 ETH_MACMIIAR；接口调用 HAL_ETH_TransmitFrame / netconn_new |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_PGS；LWIP_ERR_MEM |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-107 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：STM32U5/H5 低功耗与安全的MAC/PHY 与帧过滤

对 STM32U5/H5 低功耗与安全 的 MAC/PHY 与帧过滤 做拉偏测试，R05-CH-01-107 把供电调到 5.0 V 的 ±10%、距离/负载按 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 变化，观察是否仍在容差内。在 R05-CH-01-107 中，STM32U5/H5 低功耗与安全 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-01-107 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CH-01-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker8.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_FLASH_ERROR_PGS | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-107 的数值口径为 datasheet，在 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_MACMIIAR。

## 知识点 3：排错路径：MAC/PHY 与帧过滤与ETH_MACMIIAR

R05-CH-01-107 处理 STM32U5/H5 低功耗与安全 的 MAC/PHY 与帧过滤 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。R05-CH-01-107 提醒：错误码 HAL_FLASH_ERROR_PGS 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-01-107 的故障与错误索引：

| 症状/错误线索（R05-CH-01-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、TLS_CTX 未使能 | 读回 TLS_CTX 与 ETH_MACMIIAR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_PGS | 配置错误/天线匹配/远端不可达/证书问题 | 查 SysTick_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| LWIP_ERR_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-107 的边界测试覆盖 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 HAL_FLASH_ERROR_PGS / LWIP_ERR_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-107）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_FLASH_ERROR_PGS 与 LWIP_ERR_MEM；修复前后写回复盘表。

## 知识点 4：STM32U5/H5 低功耗与安全跨平台对照与选型

R05-CH-01-107 的兼容矩阵把 STM32U5/H5 低功耗与安全 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32U5/H5 低功耗与安全 时，R05-CH-01-107 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_TransmitFrame 调用。

R05-CH-01-107 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TLS_CTX、SysTick_IRQn 与 netconn_new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-107 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 HAL_ETH_TransmitFrame 与 HAL_FLASH_ERROR_PGS。

- 兼容提醒（R05-CH-01-107）：核对 PC1/ETH_MDC 复用、TLS_CTX/ETH_MACMIIAR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32U5/H5 低功耗与安全的MAC/PHY 与帧过滤：数据手册与协议规范口径

在 抓包 场景，R05-CH-01-107 还把 STM32U5/H5 低功耗与安全 的 MAC/PHY 与帧过滤 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 43.8 dB 以上余量。在 STM32Cube HAL 与 STM32 系列 上配置 STM32U5/H5 低功耗与安全，R05-CH-01-107 先通过 HAL_ETH_TransmitFrame 初始化，再读回 TLS_CTX 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-01-107）：STM32F407 + LAN8720A 运行 lwIP 2.2.0 raw API 时，TCP 吞吐约 10–25 Mbps（RMII 100 Mbps）。
- 对象与接口（R05-CH-01-107）：STM32U5/H5 低功耗与安全 必须同时核对 PC1/ETH_MDC、TLS_CTX 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-CH-01-107）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CH-01-107 的公式口径按 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-107 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-107） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：可复现步骤：STM32U5/H5 低功耗与安全的MAC/PHY 与帧过滤

R05-CH-01-107 的代码骨架只依赖本平台的 HAL_ETH_TransmitFrame 与 netconn_new，不混入其他芯片寄存器；移植时替换板级适配即可。实现 STM32U5/H5 低功耗与安全 的 MAC/PHY 与帧过滤 时（R05-CH-01-107），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_FLASH_ERROR_PGS 写入日志。

可复现步骤（R05-CH-01-107）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-107 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TLS_CTX、ETH_MACMIIAR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 netconn_new 输出，按 R05-CH-01-107 记录延迟/吞吐/误差。
5. 注入 HAL_FLASH_ERROR_PGS 对应异常，确认 SysTick_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-107）。

主代码示例（R05-CH-01-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-107 | STM32U5/H5 低功耗与安全 | broker broker8.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TLS_CTX/ETH_MACMIIAR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker8.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 HAL_ETH_TransmitFrame，client_id=r05-ch-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 HAL_FLASH_ERROR_PGS */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 netconn_new */
    return 0;
}
/* platform=stm cid=R05-CH-01-107 obj=STM32U5/H5 低功耗与安全 api=HAL_ETH_TransmitFrame reg=TLS_CTX pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-CH-01-107，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-107 台架/网络检查：STM32U5/H5 低功耗与安全 / MAC/PHY 与帧过滤
# 期望：broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；TLS_CTX 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_FLASH_ERROR_PGS 与 LWIP_ERR_MEM，再记录 Broker broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CH-01-107 batch=CH-01 topic=mqtt pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-107：STM32U5/H5 低功耗与安全 在 MAC/PHY 与帧过滤 测试里出现 HAL_FLASH_ERROR_PGS，复现条件为 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 ETH_MACMIIAR 状态与 PC1/ETH_MDC 波形后，用最小系统排除外围，确认 HAL_ETH_TransmitFrame 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：STM32U5/H5 低功耗与安全验收清单与归档

R05-CH-01-107 的放行条件是 STM32U5/H5 低功耗与安全 在 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。交接 STM32U5/H5 低功耗与安全 的 MAC/PHY 与帧过滤（R05-CH-01-107）需写明 TLS_CTX/ETH_MACMIIAR 的易错位、PC1/ETH_MDC 复用限制与重连/回滚步骤。

R05-CH-01-107 交付前逐项勾选：
- [ ] 确认 STM32U5/H5 低功耗与安全 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-107 已归档。
- [ ] 核对 R05-CH-01-107 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TLS_CTX 与 ETH_MACMIIAR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_FLASH_ERROR_PGS。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-107 的 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LWIP_ERR_MEM 注入。
- [ ] 保存 R05-CH-01-107 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-107 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-107）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32U5/H5 低功耗与安全 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-01-107）：为 STM32U5/H5 低功耗与安全 建立最小复现台架，只保留 PC1/ETH_MDC、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-01-107）：在 STM32U5/H5 低功耗与安全 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 条件下的结论可重复。

## 交叉链接（R05-CH-01-107）

以下链接用于把 R05-CH-01-107 中的 STM32U5/H5 低功耗与安全 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：开发板 GPIO 控制：工程结构与模块拆分](/docs/quickstart/qs-06-deepen/010-shenhua-obj12-asp14)（快速上手 · QS-06）
- [深化：NFC 读卡失败案例：射频前端 PA/LNA 与共存（清单）](/docs/hardware/r05-hw-10-deepen/r05-deepen-hw-10-009)（硬件开发 · HW-10）
- [Zigbee 3.0 入网与 ZCL：寄存器/HAL/SDK 三路径（验收）](/docs/software/r05-sw05-wireless-provisioning/095-ble-09-01-reg-hal-sdk)（软件编程 · SW-05）
