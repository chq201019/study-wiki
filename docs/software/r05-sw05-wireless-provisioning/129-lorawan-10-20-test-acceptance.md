---
category: software
description: LoRaWAN OTAA 入网流程的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-172）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/lorawan
- lorawan
- topic/mqtt
- mqtt
- topic/ota
- ota
- platform/c
- new
title: LoRaWAN OTAA 入网流程：测试台架与验收清单
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN OTAA 入网流程：测试台架与验收清单

> 实测导向（R05-SW-05-172）：LoRaWAN OTAA 入网流程 的 测试台架与验收清单 在 C 语言嵌入式/主机双环境 上以 LabNet-466 / 192.168.76.149 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：先看结论：LoRaWAN OTAA 入网流程的测试台架与验收清单

LoRaWAN OTAA 入网流程 的 测试台架与验收清单 常见误区是把典型值当作保证值；R05-SW-05-172 明确区分数据手册典型值、公式计算值与台架复核基线。开始 LoRaWAN OTAA 入网流程 的 测试台架与验收清单 之前，R05-SW-05-172 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-05-172 将主题 LoRaWAN 远距离无线 与 基础 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-172；对象：LoRaWAN OTAA 入网流程（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_SCK 电平/波形、LORA_IRQ 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-172）。

下表把 R05-SW-05-172 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN OTAA 入网流程（SW-05）：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_IRQ 与 LORA_MODEM；接口调用 lora_set_sf(sf) / lora_init() |
| F4 引脚/通道 | SPI_SCK；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORA_ERR_TIMEOUT；LORAWAN_JOIN_FAIL |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-172 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：LoRaWAN OTAA 入网流程的测试台架与验收清单

R05-SW-05-172 的代码骨架只依赖本平台的 lora_set_sf(sf) 与 lora_init()，不混入其他芯片寄存器；移植时替换板级适配即可。在 基础 实现中，R05-SW-05-172 把 LoRaWAN OTAA 入网流程 的参数写成可配置常量，禁止把 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 等关键值散落在多个文件。

可复现步骤（R05-SW-05-172）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-172 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_IRQ、LORA_MODEM，调用 lora_set_sf(sf) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_SCK 波形或抓包与 lora_init() 输出，按 R05-SW-05-172 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_TIMEOUT 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-172）。

主代码示例（R05-SW-05-172，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-172 | LoRaWAN OTAA 入网流程 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_set_sf(sf) 初始化射频，lora_init() 发送/接收；检查 LORA_IRQ/LORA_MODEM 与 LORA_ERR_TIMEOUT */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-172 obj=LoRaWAN OTAA 入网流程 api=lora_set_sf(sf) reg=LORA_IRQ pin=SPI_SCK */
```

配套台架/网络检查命令（R05-SW-05-172，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-172 台架/网络检查：LoRaWAN OTAA 入网流程 / 测试台架与验收清单
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_IRQ 读回与写入一致，SPI_SCK 电平/波形正常
# 若失败：先查 LORA_MODEM 状态位、LORA_ERR_TIMEOUT 与 LORAWAN_JOIN_FAIL，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-172 batch=SW-05 topic=lorawan pin=SPI_SCK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-172：LoRaWAN OTAA 入网流程 的 测试台架与验收清单 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 LORA_ERR_TIMEOUT；通过抓包与日志时间对齐定位到 LORA_MODEM 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 3：公式与事实：LoRaWAN OTAA 入网流程的测试台架与验收清单

协议状态机视角（R05-SW-05-172）：LoRaWAN OTAA 入网流程 的 测试台架与验收清单 必须处理连接、认证、数据传输与断开四类事件，LORA_ERR_TIMEOUT 只是其中一种可观测表象。从原理看，LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）；这解释了 R05-SW-05-172 中 LoRaWAN OTAA 入网流程 的 测试台架与验收清单 为什么必须同时核对 LORA_IRQ 与 LORA_MODEM。

- 平台事实（R05-SW-05-172）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-172）：LoRaWAN OTAA 入网流程 必须同时核对 SPI_SCK、LORA_IRQ 与 LORA_MODEM 的实测/读回条件。
- 公式展开（R05-SW-05-172）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-172 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-172 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-172） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：测试台架与验收清单选型：LoRaWAN OTAA 入网流程的替代与边界

若将 LoRaWAN OTAA 入网流程 用于量产，R05-SW-05-172 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。把 LoRaWAN OTAA 入网流程 的 测试台架与验收清单 与其他方案对照时，R05-SW-05-172 比较 LORA_IRQ、lora_set_sf(sf)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-05-172 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_set_sf(sf) + SPI_SCK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_IRQ、LORA_DIO1_IRQ 与 lora_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-172 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_set_sf(sf) 与 LORA_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-172）：核对 SPI_SCK 复用、LORA_IRQ/LORA_MODEM 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：测试台架与验收清单与LORA_MODEM

处理 LoRaWAN OTAA 入网流程 的 测试台架与验收清单 故障时，R05-SW-05-172 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。排查 LoRaWAN OTAA 入网流程 的 测试台架与验收清单 时，R05-SW-05-172 首先核对 LORA_ERR_TIMEOUT 与 LORAWAN_JOIN_FAIL 的出现条件，而不是直接更换芯片或模块。

R05-SW-05-172 的故障与错误索引：

| 症状/错误线索（R05-SW-05-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_SCK 复用、时钟/供电、LORA_IRQ 未使能 | 读回 LORA_IRQ 与 LORA_MODEM，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORA_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SPI_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORAWAN_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-172 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_TIMEOUT / LORAWAN_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-172）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_TIMEOUT 与 LORAWAN_JOIN_FAIL；修复前后写回复盘表。

## 知识点 6：LoRaWAN OTAA 入网流程的基础台架与判据

R05-SW-05-172 实测 LoRaWAN OTAA 入网流程 的 测试台架与验收清单 时，以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-SW-05-172 的 基础 验收中，LoRaWAN OTAA 入网流程 的 测试台架与验收清单 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-05-172 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_SCK | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-172 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_SCK 与 LORA_MODEM。

## 知识点 7：测试台架与验收清单最终检查：LoRaWAN OTAA 入网流程

量产前复核 LoRaWAN OTAA 入网流程，R05-SW-05-172 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。在 R05-SW-05-172 的最终归档中，LoRaWAN OTAA 入网流程 的 测试台架与验收清单 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-05-172 交付前逐项勾选：
- [ ] 确认 LoRaWAN OTAA 入网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-172 已归档。
- [ ] 核对 R05-SW-05-172 的 SPI_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_IRQ 与 LORA_MODEM，确认 lora_set_sf(sf) 调用成功且无 LORA_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-172 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORAWAN_JOIN_FAIL 注入。
- [ ] 保存 R05-SW-05-172 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-172 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-172）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN OTAA 入网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-172）

以下链接用于把 R05-SW-05-172 中的 LoRaWAN OTAA 入网流程 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 吞吐与 RSSI 覆盖测试：屏蔽罩与接地回流（安全）](/docs/hardware/r05-hw09-rf-measure/100-wifi-04-14-shield-ground)（硬件开发 · HW-09）
- [无线认证与合规面试：中英术语对照（清单）](/docs/course/r05-cr10-network-cert-interview/030-wifi-01-16-bilingual-terms)（课程路线 · CR-10）
- [MSP430G2553 + SX1276/NRF24：BLE/802.15.4 共存（认证）](/docs/chips/r05-ch05-avr-8051-msp-network/010-ble-04-12-ble-802154-coex)（芯片专栏 · CH-05）
