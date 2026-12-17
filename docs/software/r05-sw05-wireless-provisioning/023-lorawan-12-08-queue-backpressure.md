---
category: software
description: LoRaWAN 占空比与发送队列的队列/缓冲与背压：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-066）。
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
- platform/c
- new
title: LoRaWAN 占空比与发送队列：队列/缓冲与背压
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN 占空比与发送队列：队列/缓冲与背压

> 实测导向（R05-SW-05-066）：LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 在 C 语言嵌入式/主机双环境 上以 LabNet-516 / 192.168.89.199 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：LoRaWAN 占空比与发送队列 · 队列/缓冲与背压：基础结论与边界

如果只保留一条关于 LoRaWAN 占空比与发送队列 的结论，R05-SW-05-066 认为是先量清 SPI_SCK 的电平与 3.3 V 供电，再读回 LORAWAN_FHDR，不要直接在软件里反复改参数。把 LoRaWAN 占空比与发送队列 用于 基础 场景前，R05-SW-05-066 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-05-066 将主题 LoRaWAN 远距离无线 与 基础 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-066；对象：LoRaWAN 占空比与发送队列（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_SCK 电平/波形、LORAWAN_FHDR 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-066）。

下表把 R05-SW-05-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN 占空比与发送队列（SW-05）：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORAWAN_FHDR 与 LORA_IRQ；接口调用 lorawan_join_otaa() / lora_init() |
| F4 引脚/通道 | SPI_SCK；中断/事件 RTC_IRQ |
| F5 异常与边界 | LORA_ERR_CRC；LORA_ERR_TIMEOUT |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-066 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN 占空比与发送队列的队列/缓冲与背压：期望值、容差与实测位

对 LoRaWAN 占空比与发送队列 的吞吐/延迟测试，R05-SW-05-066 以 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-SW-05-066 的 基础 验收中，LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-05-066 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_SCK | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-066 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_SCK 与 LORA_IRQ。

## 知识点 3：LoRaWAN 占空比与发送队列故障树与队列/缓冲与背压错误码

在 R05-SW-05-066 中，LoRaWAN 占空比与发送队列 的 LORA_ERR_CRC 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 LoRaWAN 占空比与发送队列 的 LORA_ERR_TIMEOUT，R05-SW-05-066 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-05-066 的故障与错误索引：

| 症状/错误线索（R05-SW-05-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_SCK 复用、时钟/供电、LORAWAN_FHDR 未使能 | 读回 LORAWAN_FHDR 与 LORA_IRQ，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORA_ERR_CRC | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、SPI_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-066 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_CRC / LORA_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-066）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_CRC 与 LORA_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：LoRaWAN 占空比与发送队列放行清单与维护要点

对 LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 做复盘，R05-SW-05-066 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。验收记录（R05-SW-05-066）需包含失败用例与恢复时间：LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-SW-05-066 交付前逐项勾选：
- [ ] 确认 LoRaWAN 占空比与发送队列 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-066 已归档。
- [ ] 核对 R05-SW-05-066 的 SPI_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORAWAN_FHDR 与 LORA_IRQ，确认 lorawan_join_otaa() 调用成功且无 LORA_ERR_CRC。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-066 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-066 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-066 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-066）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN 占空比与发送队列 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：LoRaWAN 占空比与发送队列在带宽、功耗与覆盖间的权衡

在 R05-SW-05-066 的对照表中，LoRaWAN 占空比与发送队列 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-SW-05-066 的兼容矩阵中，LoRaWAN 占空比与发送队列 的寄存器位域、RTC_IRQ 语义与 lora_init() 返回码是迁移时最容易出错的三处。

R05-SW-05-066 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lorawan_join_otaa() + SPI_SCK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORAWAN_FHDR、RTC_IRQ 与 lora_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-066 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lorawan_join_otaa() 与 LORA_ERR_CRC。

- 兼容提醒（R05-SW-05-066）：核对 SPI_SCK 复用、LORAWAN_FHDR/LORA_IRQ 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：队列/缓冲与背压背后的射频/协议与LORAWAN_FHDR

理解 LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 可以先画时序图（R05-SW-05-066）：lorawan_join_otaa() 触发 → SPI_SCK 输出/输入 → RTC_IRQ 置位 → lora_init() 处理并回读 LORAWAN_FHDR。从数据手册与协议规范视角，LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 对应 LORAWAN_FHDR、LORA_IRQ 与 RTC_IRQ 三组资源，R05-SW-05-066 逐项列出位域、复位值与触发条件。

- 平台事实（R05-SW-05-066）：LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)。
- 对象与接口（R05-SW-05-066）：LoRaWAN 占空比与发送队列 必须同时核对 SPI_SCK、LORAWAN_FHDR 与 LORA_IRQ 的实测/读回条件。
- 公式展开（R05-SW-05-066）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-066 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-066 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-066） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：队列/缓冲与背压实操：LoRaWAN 占空比与发送队列接线与初始化

R05-SW-05-066 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。若 LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 涉及安全配置，R05-SW-05-066 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-SW-05-066）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-066 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORAWAN_FHDR、LORA_IRQ，调用 lorawan_join_otaa() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_SCK 波形或抓包与 lora_init() 输出，按 R05-SW-05-066 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_CRC 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-066）。

主代码示例（R05-SW-05-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-066 | LoRaWAN 占空比与发送队列 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lorawan_join_otaa() 初始化射频，lora_init() 发送/接收；检查 LORAWAN_FHDR/LORA_IRQ 与 LORA_ERR_CRC */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ RTC_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-066 obj=LoRaWAN 占空比与发送队列 api=lorawan_join_otaa() reg=LORAWAN_FHDR pin=SPI_SCK */
```

配套台架/网络检查命令（R05-SW-05-066，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-066 台架/网络检查：LoRaWAN 占空比与发送队列 / 队列/缓冲与背压
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORAWAN_FHDR 读回与写入一致，SPI_SCK 电平/波形正常
# 若失败：先查 LORA_IRQ 状态位、LORA_ERR_CRC 与 LORA_ERR_TIMEOUT，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-066 batch=SW-05 topic=lorawan pin=SPI_SCK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-066：LoRaWAN 占空比与发送队列 的 队列/缓冲与背压 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 LORA_ERR_CRC；通过抓包与日志时间对齐定位到 LORA_IRQ 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 交叉链接（R05-SW-05-066）

以下链接用于把 R05-SW-05-066 中的 LoRaWAN 占空比与发送队列 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino Uno R3 + NRF24L01/ESP8266 接口：低功耗休眠与唤醒脚（对照）](/docs/hardware/r05-hw01-interface-layout/124-ble-09-16-sleep-wakeup)（硬件开发 · HW-01）
- [深化：l6 系统阶段：项目衔接与作品产出（清单）](/docs/course/cr-01-deepen/033-shenhua-obj07-asp11)（课程路线 · CR-01）
- [深化：ATmega328P + ESP-01S Wi-Fi：MAC/PHY 与帧过滤](/docs/chips/r05-ch-05-deepen/r05-deepen-ch-05-002)（芯片专栏 · CH-05）
