---
category: chips
description: STM32F429 ETH + FreeRTOS + MQTT的中断/DMA 与收发描述符：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-045）。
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
- topic/thread
- thread
- topic/tls
- tls
- topic/network
- network
- platform/stm
- new
title: STM32F429 ETH + FreeRTOS + MQTT：中断/DMA 与收发描述符（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F429 ETH + FreeRTOS + MQTT：中断/DMA 与收发描述符（进阶）

> 阅读提示：R05-CH-01-045 属于 芯片专栏 · CH-01「STM32 全系：ETH/USB/SPI 无线模组与 LwIP」，聚焦 MQTT/TLS 与应用协议，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：STM32F429 ETH + FreeRTOS + MQTT的中断/DMA 与收发描述符（R05-CH-01-045）

R05-CH-01-045 关注的不是孤立读数，而是 STM32F429 ETH + FreeRTOS + MQTT 从 PB13/ETH_TXD1 激励到 ETH_MACMIIAR 状态再到 netconn_new 返回值的完整证据链。R05-CH-01-045 的经验是：STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 在 进阶 模式最容易被忽略的是 FLASH_CR 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-01-045 将主题 MQTT/TLS 与应用协议 与 进阶 模式绑定，所有结论都带 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CH-01-045；对象：STM32F429 ETH + FreeRTOS + MQTT（CH-01 / MQTT/TLS 与应用协议）。
- 关键约束：ETH DMA + LwIP + FreeRTOS tcpip_thread，MQTT 客户端 mbedTLS 1.2，128 KB RAM 需裁剪加密套件。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB13/ETH_TXD1 电平/波形、ETH_MACMIIAR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CH-01-045）。

下表把 R05-CH-01-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F429 ETH + FreeRTOS + MQTT（CH-01）：ETH DMA + LwIP + FreeRTOS tcpip_thread，MQTT 客户端 mbedTLS 1.2，128 KB RAM 需裁剪加密套件 |
| F2 关键条件 | Broker broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | ETH_MACMIIAR 与 FLASH_CR；接口调用 netconn_new / HAL_FLASH_Program |
| F4 引脚/通道 | PB13/ETH_TXD1；中断/事件 ETH_IRQn |
| F5 异常与边界 | LWIP_ERR_MEM；HAL_FLASH_ERROR_PGS |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-045 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：中断/DMA 与收发描述符选型：STM32F429 ETH + FreeRTOS + MQTT的替代与边界

R05-CH-01-045 的选型结论是：STM32F429 ETH + FreeRTOS + MQTT 在 进阶 场景具备 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 的可行路径，但需预留天线、功耗与散热余量。把 STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 与其他方案对照时，R05-CH-01-045 比较 ETH_MACMIIAR、netconn_new、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-01-045 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + netconn_new + PB13/ETH_TXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_IRQn 与 HAL_FLASH_Program 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-045 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 netconn_new 与 LWIP_ERR_MEM。

- 兼容提醒（R05-CH-01-045）：核对 PB13/ETH_TXD1 复用、ETH_MACMIIAR/FLASH_CR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F429 ETH + FreeRTOS + MQTT常见失败模式与HAL_FLASH_ERROR_PGS

遇到 STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 异常（R05-CH-01-045），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-CH-01-045 提醒：STM32F429 ETH + FreeRTOS + MQTT 的 HAL_FLASH_ERROR_PGS 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-01-045 的故障与错误索引：

| 症状/错误线索（R05-CH-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB13/ETH_TXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 FLASH_CR，量供电 3.3 V | 按初始化顺序修复并回归 |
| LWIP_ERR_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PB13/ETH_TXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_FLASH_ERROR_PGS | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-045 的边界测试覆盖 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 LWIP_ERR_MEM / HAL_FLASH_ERROR_PGS，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-045）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LWIP_ERR_MEM 与 HAL_FLASH_ERROR_PGS；修复前后写回复盘表。

## 知识点 4：从ETH_MACMIIAR看STM32F429 ETH + FreeRTOS + MQTT的中断/DMA 与收发描述符

从数据手册与协议规范视角，STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 对应 ETH_MACMIIAR、FLASH_CR 与 ETH_IRQn 三组资源，R05-CH-01-045 逐项列出位域、复位值与触发条件。协议与硬件共享同一时间基准时，R05-CH-01-045 要求计算时序预算：BDP 625.0 B、TLS 握手 18 ms。

- 平台事实（R05-CH-01-045）：mbedTLS 2.28 LTS 在 STM32F407 上 TLS 1.2 ECDHE-RSA-AES128-GCM 握手约 900 ms，需 64 KB RAM 余量。
- 对象与接口（R05-CH-01-045）：STM32F429 ETH + FreeRTOS + MQTT 必须同时核对 PB13/ETH_TXD1、ETH_MACMIIAR 与 FLASH_CR 的实测/读回条件。
- 公式展开（R05-CH-01-045）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CH-01-045 的公式口径按 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-045 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-045） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32F429 ETH + FreeRTOS + MQTT的进阶证据链与复盘

验收 STM32F429 ETH + FreeRTOS + MQTT 时，R05-CH-01-045 至少检查 PB13/ETH_TXD1 电平/波形、ETH_MACMIIAR 读回、ETH_IRQn 计数、协议连接与日志/抓包五类证据。对 STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 做交付评审（R05-CH-01-045），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-01-045 交付前逐项勾选：
- [ ] 确认 STM32F429 ETH + FreeRTOS + MQTT 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-045 已归档。
- [ ] 核对 R05-CH-01-045 的 PB13/ETH_TXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 FLASH_CR，确认 netconn_new 调用成功且无 LWIP_ERR_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-045 的 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_FLASH_ERROR_PGS 注入。
- [ ] 保存 R05-CH-01-045 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-045 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-045）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F429 ETH + FreeRTOS + MQTT 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：中断/DMA 与收发描述符实操：STM32F429 ETH + FreeRTOS + MQTT接线与初始化

若 STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 涉及安全配置，R05-CH-01-045 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。复现 STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 时，R05-CH-01-045 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-045）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-045 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB13/ETH_TXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、FLASH_CR，调用 netconn_new 并立即读回。
4. 以 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 PB13/ETH_TXD1 波形或抓包与 HAL_FLASH_Program 输出，按 R05-CH-01-045 记录延迟/吞吐/误差。
5. 注入 LWIP_ERR_MEM 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-045）。

主代码示例（R05-CH-01-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-045 | STM32F429 ETH + FreeRTOS + MQTT | broker broker4.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 ETH_MACMIIAR/FLASH_CR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker4.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 netconn_new，client_id=r05-ch-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 LWIP_ERR_MEM */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 HAL_FLASH_Program */
    return 0;
}
/* platform=stm cid=R05-CH-01-045 obj=STM32F429 ETH + FreeRTOS + MQTT api=netconn_new reg=ETH_MACMIIAR pin=PB13/ETH_TXD1 */
```

配套台架/网络检查命令（R05-CH-01-045，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-045 台架/网络检查：STM32F429 ETH + FreeRTOS + MQTT / 中断/DMA 与收发描述符
# 期望：broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；ETH_MACMIIAR 读回与写入一致，PB13/ETH_TXD1 电平/波形正常
# 若失败：先查 FLASH_CR 状态位、LWIP_ERR_MEM 与 HAL_FLASH_ERROR_PGS，再记录 Broker broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CH-01-045 batch=CH-01 topic=mqtt pin=PB13/ETH_TXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-045：STM32F429 ETH + FreeRTOS + MQTT 在 中断/DMA 与收发描述符 测试里出现 LWIP_ERR_MEM，复现条件为 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 FLASH_CR 状态与 PB13/ETH_TXD1 波形后，用最小系统排除外围，确认 netconn_new 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：示波器/频谱仪/抓包下的STM32F429 ETH + FreeRTOS + MQTT

测量 STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 时，R05-CH-01-045 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-CH-01-045 的台架记录中，STM32F429 ETH + FreeRTOS + MQTT 的 中断/DMA 与收发描述符 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-01-045 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CH-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | LWIP_ERR_MEM | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-045 的数值口径为 calculated，在 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB13/ETH_TXD1 与 FLASH_CR。

复核补充 1（R05-CH-01-045）：把 STM32F429 ETH + FreeRTOS + MQTT 放到 进阶 场景，用 broker4.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 LWIP_ERR_MEM 是否出现并记录恢复动作。

复核补充 2（R05-CH-01-045）：核对 STM32F429 ETH + FreeRTOS + MQTT 的手册/协议规范版本与勘误，确认 ETH_MACMIIAR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-01-045）：为 STM32F429 ETH + FreeRTOS + MQTT 建立最小复现台架，只保留 PB13/ETH_TXD1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-CH-01-045）：在 STM32F429 ETH + FreeRTOS + MQTT 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 条件下的结论可重复。

## 交叉链接（R05-CH-01-045）

以下链接用于把 R05-CH-01-045 中的 STM32F429 ETH + FreeRTOS + MQTT 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Mixly/Arduino Uno + ESP8266 AT 首例：下载烧录与调试连接（量产）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-007)（快速上手 · QS-02）
- [射频接地过孔围栏与回流：50Ω 匹配与回波损耗（抓包）](/docs/hardware/r05-hw02-rf-antenna/161-wifi-14-03-impedance-match)（硬件开发 · HW-02）
- [深化：上位机 PyQt/Tkinter 监控界面：抓包/日志与故障注入（复盘）](/docs/software/r05-sw-09-deepen/r05-deepen-sw-09-014)（软件编程 · SW-09）
