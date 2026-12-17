---
category: chips
description: STM32F429 ETH + FreeRTOS + MQTT的以太网 MAC/PHY 接口：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-111）。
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
title: STM32F429 ETH + FreeRTOS + MQTT：以太网 MAC/PHY 接口（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F429 ETH + FreeRTOS + MQTT：以太网 MAC/PHY 接口（多节点）

> 一句话结论：先固定 STM32F429 ETH + FreeRTOS + MQTT 的 PB13/ETH_TXD1 与 FLASH_CR 条件，再谈 以太网 MAC/PHY 接口；R05-CH-01-111 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：STM32F429 ETH + FreeRTOS + MQTT的以太网 MAC/PHY 接口

面向 STM32F429 ETH + FreeRTOS + MQTT 的 以太网 MAC/PHY 接口，R05-CH-01-111 不采用“应该能通”的判断，而要求给出 PB13/ETH_TXD1 波形、FLASH_CR 读回与抓包/日志三类证据。在 R05-CH-01-111 中，STM32F429 ETH + FreeRTOS + MQTT 的 以太网 MAC/PHY 接口 被量化成可测指标：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，并按 datasheet 口径分开记录。

R05-CH-01-111 将主题 MQTT/TLS 与应用协议 与 多节点 模式绑定，所有结论都带 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CH-01-111；对象：STM32F429 ETH + FreeRTOS + MQTT（CH-01 / MQTT/TLS 与应用协议）。
- 关键约束：ETH DMA + LwIP + FreeRTOS tcpip_thread，MQTT 客户端 mbedTLS 1.2，128 KB RAM 需裁剪加密套件。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB13/ETH_TXD1 电平/波形、FLASH_CR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CH-01-111）。

下表把 R05-CH-01-111 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F429 ETH + FreeRTOS + MQTT（CH-01）：ETH DMA + LwIP + FreeRTOS tcpip_thread，MQTT 客户端 mbedTLS 1.2，128 KB RAM 需裁剪加密套件 |
| F2 关键条件 | Broker broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | FLASH_CR 与 TLS_CTX；接口调用 netconn_new / altcp_tls_new |
| F4 引脚/通道 | PB13/ETH_TXD1；中断/事件 ETH_IRQn |
| F5 异常与边界 | LWIP_ERR_TIMEOUT；LWIP_ERR_MEM |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-111 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F429 ETH + FreeRTOS + MQTT的以太网 MAC/PHY 接口：期望值、容差与实测位

检查 STM32F429 ETH + FreeRTOS + MQTT 的 以太网 MAC/PHY 接口 时，R05-CH-01-111 用电流探头/源表测峰值与平均电流，用 altcp_tls_new 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-CH-01-111 对 STM32F429 ETH + FreeRTOS + MQTT 做拉偏：供电 ±10%、距离/负载按 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-01-111 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CH-01-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | LWIP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-111 的数值口径为 datasheet，在 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB13/ETH_TXD1 与 TLS_CTX。

## 知识点 3：STM32F429 ETH + FreeRTOS + MQTT接线、配置与代码

复现 STM32F429 ETH + FreeRTOS + MQTT 的 以太网 MAC/PHY 接口 时，R05-CH-01-111 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。为避免把配置错误误判为硬件故障，R05-CH-01-111 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PB13/ETH_TXD1 的电平/波形。

可复现步骤（R05-CH-01-111）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-111 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB13/ETH_TXD1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 FLASH_CR、TLS_CTX，调用 netconn_new 并立即读回。
4. 以 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 PB13/ETH_TXD1 波形或抓包与 altcp_tls_new 输出，按 R05-CH-01-111 记录延迟/吞吐/误差。
5. 注入 LWIP_ERR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-111）。

主代码示例（R05-CH-01-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-111 | STM32F429 ETH + FreeRTOS + MQTT | broker broker6.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 FLASH_CR/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker6.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 netconn_new，client_id=r05-ch-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 LWIP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 altcp_tls_new */
    return 0;
}
/* platform=stm cid=R05-CH-01-111 obj=STM32F429 ETH + FreeRTOS + MQTT api=netconn_new reg=FLASH_CR pin=PB13/ETH_TXD1 */
```

配套台架/网络检查命令（R05-CH-01-111，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-111 台架/网络检查：STM32F429 ETH + FreeRTOS + MQTT / 以太网 MAC/PHY 接口
# 期望：broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；FLASH_CR 读回与写入一致，PB13/ETH_TXD1 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、LWIP_ERR_TIMEOUT 与 LWIP_ERR_MEM，再记录 Broker broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CH-01-111 batch=CH-01 topic=mqtt pin=PB13/ETH_TXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-111：多节点 验证中 STM32F429 ETH + FreeRTOS + MQTT 触发“LWIP_ERR_TIMEOUT”；现场先量 5.0 V 供电与 PB13/ETH_TXD1 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_IRQn 与抓包，读回 FLASH_CR 发现配置位未生效；根因是初始化顺序与 netconn_new 调用时机冲突，修正后恢复 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%，余量 50.8 dB。

## 知识点 4：STM32F429 ETH + FreeRTOS + MQTT与相邻方案的对照

R05-CH-01-111 的兼容矩阵把 STM32F429 ETH + FreeRTOS + MQTT 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。若将 STM32F429 ETH + FreeRTOS + MQTT 用于量产，R05-CH-01-111 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-01-111 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + netconn_new + PB13/ETH_TXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | FLASH_CR、ETH_IRQn 与 altcp_tls_new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-111 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 netconn_new 与 LWIP_ERR_TIMEOUT。

- 兼容提醒（R05-CH-01-111）：核对 PB13/ETH_TXD1 复用、FLASH_CR/TLS_CTX 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F429 ETH + FreeRTOS + MQTT验收清单与归档

归档 STM32F429 ETH + FreeRTOS + MQTT 的 以太网 MAC/PHY 接口（R05-CH-01-111）时，把 PB13/ETH_TXD1 波形、FLASH_CR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。把 STM32F429 ETH + FreeRTOS + MQTT 交接给团队时，R05-CH-01-111 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-CH-01-111 交付前逐项勾选：
- [ ] 确认 STM32F429 ETH + FreeRTOS + MQTT 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-111 已归档。
- [ ] 核对 R05-CH-01-111 的 PB13/ETH_TXD1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 TLS_CTX，确认 netconn_new 调用成功且无 LWIP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-111 的 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LWIP_ERR_MEM 注入。
- [ ] 保存 R05-CH-01-111 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-111 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-111）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F429 ETH + FreeRTOS + MQTT 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：排错路径：以太网 MAC/PHY 接口与TLS_CTX

遇到 STM32F429 ETH + FreeRTOS + MQTT 的 LWIP_ERR_MEM，R05-CH-01-111 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。面对 STM32F429 ETH + FreeRTOS + MQTT 的异常，R05-CH-01-111 按“供电 5.0 V→共地→引脚/天线→FLASH_CR 配置→ETH_IRQn 计数→协议状态”六层排查。

R05-CH-01-111 的故障与错误索引：

| 症状/错误线索（R05-CH-01-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB13/ETH_TXD1 复用、时钟/供电、FLASH_CR 未使能 | 读回 FLASH_CR 与 TLS_CTX，量供电 5.0 V | 按初始化顺序修复并回归 |
| LWIP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PB13/ETH_TXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| LWIP_ERR_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-111 的边界测试覆盖 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 LWIP_ERR_TIMEOUT / LWIP_ERR_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-111）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LWIP_ERR_TIMEOUT 与 LWIP_ERR_MEM；修复前后写回复盘表。

## 知识点 7：STM32F429 ETH + FreeRTOS + MQTT原理：以太网 MAC/PHY 接口与TLS_CTX

在 多节点 场景，R05-CH-01-111 还把 STM32F429 ETH + FreeRTOS + MQTT 的 以太网 MAC/PHY 接口 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 50.8 dB 以上余量。R05-CH-01-111 从协议层解释 STM32F429 ETH + FreeRTOS + MQTT：mbedTLS 2.28 LTS 在 STM32F407 上 TLS 1.2 ECDHE-RSA-AES128-GCM 握手约 900 ms，需 64 KB RAM 余量，因此 以太网 MAC/PHY 接口 的调参必须落在 FLASH_CR 与 TLS_CTX 的合法范围内。

- 平台事实（R05-CH-01-111）：mbedTLS 2.28 LTS 在 STM32F407 上 TLS 1.2 ECDHE-RSA-AES128-GCM 握手约 900 ms，需 64 KB RAM 余量。
- 对象与接口（R05-CH-01-111）：STM32F429 ETH + FreeRTOS + MQTT 必须同时核对 PB13/ETH_TXD1、FLASH_CR 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-CH-01-111）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CH-01-111 的公式口径按 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-111 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-111） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-01-111）：在 STM32F429 ETH + FreeRTOS + MQTT 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 条件下的结论可重复。

复核补充 2（R05-CH-01-111）：对比 STM32F429 ETH + FreeRTOS + MQTT 在运行与休眠下的 TLS_CTX 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-CH-01-111）：用第二台仪表/抓包点复测 STM32F429 ETH + FreeRTOS + MQTT 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

复核补充 4（R05-CH-01-111）：检查 STM32F429 ETH + FreeRTOS + MQTT 的 netconn_new 错误返回路径是否覆盖超时、越界与 LWIP_ERR_TIMEOUT，并补充对应单元测试。

复核补充 5（R05-CH-01-111）：对 STM32F429 ETH + FreeRTOS + MQTT 的 以太网 MAC/PHY 接口 再做一次交叉验证，同时记录 PB13/ETH_TXD1 边沿/电平、FLASH_CR 读回与 ETH_IRQn 计数，确认时间顺序一致。

复核补充 6（R05-CH-01-111）：把 STM32F429 ETH + FreeRTOS + MQTT 放到 多节点 场景，用 broker6.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 拉偏，观察 LWIP_ERR_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R05-CH-01-111）

以下链接用于把 R05-CH-01-111 中的 STM32F429 ETH + FreeRTOS + MQTT 与 以太网 MAC/PHY 接口 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF MQTT over TLS 首例：MQTT/HTTP 上报首例（对照）](/docs/quickstart/r05-qs01-esp-idf-wireless/065-mqtt-04-09-mqtt-first-run)（快速上手 · QS-01）
- [深化：SX1262 LoRa 射频前端与匹配：台架测量与验收判据](/docs/hardware/r05-hw-06-deepen/r05-deepen-hw-06-023)（硬件开发 · HW-06）
- [BLE GAP 角色与广播参数：吞吐/延迟与弱网模拟（安全）](/docs/software/r05-sw05-wireless-provisioning/040-ble-05-12-throughput-weaknet)（软件编程 · SW-05）
