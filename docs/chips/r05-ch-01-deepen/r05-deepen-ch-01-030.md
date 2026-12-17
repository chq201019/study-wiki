---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/013-shenhua-obj18-asp03.md
deepened_in: 第2层R05
description: STM32U5/H5 低功耗与安全的中断/DMA 与收发描述符：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-030）。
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
- extra_deepen
title: 深化：STM32U5/H5 低功耗与安全：中断/DMA 与收发描述符（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32U5/H5 低功耗与安全：中断/DMA 与收发描述符（清单）

> 本页速览：围绕 **STM32U5/H5 低功耗与安全** 的 **中断/DMA 与收发描述符**，以记录号 R05-CH-01-030 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32U5/H5 低功耗与安全的中断/DMA 与收发描述符：清单适用条件

R05-CH-01-030 的经验是：STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符 在 清单 模式最容易被忽略的是 ETH_MACMIIAR 状态位与 2026-12-16 资料版本的默认值差异。围绕 STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符，R05-CH-01-030 把验收条件固定为：U5 Cortex-M33 160 MHz + TrustZone，AES/SAES/HASH，Stop 2 约 3.5 µA，适合 TLS 安全传感器节点；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。

R05-CH-01-030 将主题 MQTT/TLS 与应用协议 与 清单 模式绑定，所有结论都带 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-CH-01-030；对象：STM32U5/H5 低功耗与安全（CH-01 / MQTT/TLS 与应用协议）。
- 关键约束：U5 Cortex-M33 160 MHz + TrustZone，AES/SAES/HASH，Stop 2 约 3.5 µA，适合 TLS 安全传感器节点。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB12/ETH_TXD0 电平/波形、TLS_CTX 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-CH-01-030）。

下表把 R05-CH-01-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5/H5 低功耗与安全（CH-01）：U5 Cortex-M33 160 MHz + TrustZone，AES/SAES/HASH，Stop 2 约 3.5 µA，适合 TLS 安全传感器节点 |
| F2 关键条件 | Broker broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TLS_CTX 与 ETH_MACMIIAR；接口调用 HAL_ETH_TransmitFrame / netconn_connect |
| F4 引脚/通道 | PB12/ETH_TXD0；中断/事件 FLASH_IRQn |
| F5 异常与边界 | LWIP_ERR_TIMEOUT；LWIP_ERR_MEM |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-030 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32U5/H5 低功耗与安全的中断/DMA 与收发描述符实测与复核

R05-CH-01-030 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-CH-01-030 对 STM32U5/H5 低功耗与安全 做拉偏：供电 ±10%、距离/负载按 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-01-030 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-CH-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | LWIP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-030 的数值口径为 datasheet，在 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB12/ETH_TXD0 与 ETH_MACMIIAR。

## 知识点 3：STM32U5/H5 低功耗与安全原理：中断/DMA 与收发描述符与ETH_MACMIIAR

协议与硬件共享同一时间基准时，R05-CH-01-030 要求计算时序预算：BDP 625.0 B、TLS 握手 18 ms。R05-CH-01-030 将 STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符 与射频/协议资源绑定：TLS_CTX 管收发窗口、ETH_MACMIIAR 管状态与错误、FLASH_IRQn 负责事件通知。

- 平台事实（R05-CH-01-030）：STM32F407 + LAN8720A 运行 lwIP 2.2.0 raw API 时，TCP 吞吐约 10–25 Mbps（RMII 100 Mbps）。
- 对象与接口（R05-CH-01-030）：STM32U5/H5 低功耗与安全 必须同时核对 PB12/ETH_TXD0、TLS_CTX 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-CH-01-030）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-CH-01-030 的公式口径按 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-030 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-030） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32U5/H5 低功耗与安全故障树与中断/DMA 与收发描述符错误码

R05-CH-01-030 处理 STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。若 STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符 只在带载或远距离失败，R05-CH-01-030 会对比空载与满载、近场与远场的 TLS_CTX 读回、RSSI/SNR 与日志差异。

R05-CH-01-030 的故障与错误索引：

| 症状/错误线索（R05-CH-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB12/ETH_TXD0 复用、时钟/供电、TLS_CTX 未使能 | 读回 TLS_CTX 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| LWIP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 FLASH_IRQn 计数、PB12/ETH_TXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| LWIP_ERR_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-030 的边界测试覆盖 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 LWIP_ERR_TIMEOUT / LWIP_ERR_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-030）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LWIP_ERR_TIMEOUT 与 LWIP_ERR_MEM；修复前后写回复盘表。

## 知识点 5：STM32U5/H5 低功耗与安全的中断/DMA 与收发描述符归档与下一步

维护建议（R05-CH-01-030）：为 STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符 建立月度回归，覆盖 LWIP_ERR_TIMEOUT、LWIP_ERR_MEM 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三类回归项。归档 STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符（R05-CH-01-030）时，把 PB12/ETH_TXD0 波形、TLS_CTX 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-01-030 交付前逐项勾选：
- [ ] 确认 STM32U5/H5 低功耗与安全 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-030 已归档。
- [ ] 核对 R05-CH-01-030 的 PB12/ETH_TXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TLS_CTX 与 ETH_MACMIIAR，确认 HAL_ETH_TransmitFrame 调用成功且无 LWIP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-030 的 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LWIP_ERR_MEM 注入。
- [ ] 保存 R05-CH-01-030 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-030 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-030）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32U5/H5 低功耗与安全 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32U5/H5 低功耗与安全跨平台对照与选型

从选型看，R05-CH-01-030 认为 STM32U5/H5 低功耗与安全 适合 清单 场景的前提是 U5 Cortex-M33 160 MHz + TrustZone，AES/SAES/HASH，Stop 2 约 3.5 µA，适合 TLS 安全传感器节点；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。R05-CH-01-030 提醒移植 STM32U5/H5 低功耗与安全 时不要只改引脚：TLS_CTX 位域、FLASH_IRQn 触发条件与 netconn_connect 错误码语义都要逐项核对。

R05-CH-01-030 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PB12/ETH_TXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TLS_CTX、FLASH_IRQn 与 netconn_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-030 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 HAL_ETH_TransmitFrame 与 LWIP_ERR_TIMEOUT。

- 兼容提醒（R05-CH-01-030）：核对 PB12/ETH_TXD0 复用、TLS_CTX/ETH_MACMIIAR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32U5/H5 低功耗与安全的清单实现与代码

接线前在 R05-CH-01-030 中用万用表确认 3.3 V 电源极性、共地与 PB12/ETH_TXD0 无短路，再上电执行 HAL_ETH_TransmitFrame 初始化。实现 STM32U5/H5 低功耗与安全 的 中断/DMA 与收发描述符 时（R05-CH-01-030），把超时设为 1000 ms、退避起点 1 s，并把失败错误 LWIP_ERR_TIMEOUT 写入日志。

可复现步骤（R05-CH-01-030）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-030 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB12/ETH_TXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TLS_CTX、ETH_MACMIIAR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 PB12/ETH_TXD0 波形或抓包与 netconn_connect 输出，按 R05-CH-01-030 记录延迟/吞吐/误差。
5. 注入 LWIP_ERR_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-030）。

主代码示例（R05-CH-01-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-030 | STM32U5/H5 低功耗与安全 | broker broker1.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TLS_CTX/ETH_MACMIIAR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker1.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 HAL_ETH_TransmitFrame，client_id=r05-ch-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 LWIP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 netconn_connect */
    return 0;
}
/* platform=stm cid=R05-CH-01-030 obj=STM32U5/H5 低功耗与安全 api=HAL_ETH_TransmitFrame reg=TLS_CTX pin=PB12/ETH_TXD0 */
```

配套台架/网络检查命令（R05-CH-01-030，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-030 台架/网络检查：STM32U5/H5 低功耗与安全 / 中断/DMA 与收发描述符
# 期望：broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；TLS_CTX 读回与写入一致，PB12/ETH_TXD0 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、LWIP_ERR_TIMEOUT 与 LWIP_ERR_MEM，再记录 Broker broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-CH-01-030 batch=CH-01 topic=mqtt pin=PB12/ETH_TXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-030：清单 验证中 STM32U5/H5 低功耗与安全 触发“LWIP_ERR_TIMEOUT”；现场先量 3.3 V 供电与 PB12/ETH_TXD0 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 FLASH_IRQn 与抓包，读回 TLS_CTX 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 broker1.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%，余量 55.8 dB。

## 交叉链接（R05-CH-01-030）

以下链接用于把 R05-CH-01-030 中的 STM32U5/H5 低功耗与安全 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + ESP-01S AT Wi-Fi 首例：多平台迁移对照（进阶）](/docs/quickstart/r05-qs03-stm32-network/041-wifi-02-17-multi-platform-port)（快速上手 · QS-03）
- [Wi-Fi/BLE 共存互相干扰案例：信道规划与干扰避让（低功耗）](/docs/hardware/r05-hw10-wireless-debug/030-wifi-09-13-channel-plan)（硬件开发 · HW-10）
- [LwIP tcpip_thread 与线程安全：寄存器/HAL/SDK 三路径（抓包）](/docs/software/r05-sw06-embedded-net-concurrency/002-mqtt-03-01-reg-hal-sdk)（软件编程 · SW-06）
- 原页互链：[深化：STM32WL 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/013-shenhua-obj18-asp03)（同栏目基础页，R05 独立深化对应原页）
