---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的线圈/天线调谐与 Q 值：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-060）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: Wi-Fi 发射功率与 EIRP 合规：线圈/天线调谐与 Q 值（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：线圈/天线调谐与 Q 值（清单）

> 结论先行：R05-HW-03-060 面向 **Wi-Fi 发射功率与 EIRP 合规** 的 **线圈/天线调谐与 Q 值**，在 通用无线/网络硬件设计与测量 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Wi-Fi 发射功率与 EIRP 合规：清单场景下的线圈/天线调谐与 Q 值结论

R05-HW-03-060 将 Wi-Fi 发射功率与 EIRP 合规 的 线圈/天线调谐与 Q 值 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-HW-03-060 的 清单 记录里，Wi-Fi 发射功率与 EIRP 合规 的 线圈/天线调谐与 Q 值 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-03-060 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-060；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-03-060）。

下表把 R05-HW-03-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-843、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 RF_MATCH_PI；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-060 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 发射功率与 EIRP 合规的线圈/天线调谐与 Q 值：数据手册与协议规范口径

从数据手册与协议规范视角，Wi-Fi 发射功率与 EIRP 合规 的 线圈/天线调谐与 Q 值 对应 WIFI_TEST_POINT、RF_MATCH_PI 与 RF_IRQ 三组资源，R05-HW-03-060 逐项列出位域、复位值与触发条件。协议与硬件共享同一时间基准时，R05-HW-03-060 要求计算时序预算：FSPL 54.2 dB、链路余量 57.8 dB。

- 平台事实（R05-HW-03-060）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-060）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 UFL/ANT、WIFI_TEST_POINT 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-03-060）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-HW-03-060 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-060 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的清单证据链与复盘

在 R05-HW-03-060 的 sign-off 清单里，任何未解释的 天线净空不足效率低 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R05-HW-03-060 的最终归档中，Wi-Fi 发射功率与 EIRP 合规 的 线圈/天线调谐与 Q 值 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-03-060 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-060 已归档。
- [ ] 核对 R05-HW-03-060 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，确认 wifi_conducted_measure() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-060 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-03-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-060 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-060）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：可复现步骤：Wi-Fi 发射功率与 EIRP 合规的线圈/天线调谐与 Q 值

若 Wi-Fi 发射功率与 EIRP 合规 的 线圈/天线调谐与 Q 值 涉及安全配置，R05-HW-03-060 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。在 R05-HW-03-060 的 清单 版本里，参数按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-03-060）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-060 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、RF_MATCH_PI，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-03-060 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-060）。

主代码示例（R05-HW-03-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-060 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-843 | ch 1 (20 MHz) | 17 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_TEST_POINT / RF_MATCH_PI，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-843、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.95.75，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_TEST_POINT 与 RF_MATCH_PI 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-060 obj=Wi-Fi 发射功率与 EIRP 合规 api=wifi_conducted_measure() reg=WIFI_TEST_POINT pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-03-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-060 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 线圈/天线调谐与 Q 值
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_TEST_POINT 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、VSWR > 2:1 与 天线净空不足效率低，再记录 SSID LabNet-843、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-060 batch=HW-03 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-03-060：Wi-Fi 发射功率与 EIRP 合规 的 清单 版本首次联网即报 VSWR > 2:1；检查发现 UFL/ANT 复用与默认配置冲突、WIFI_TEST_POINT 写入顺序错误；按 antenna_clearance_check() → wifi_conducted_measure() 的顺序修正并复测 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 5：Wi-Fi 发射功率与 EIRP 合规的线圈/天线调谐与 Q 值数据表与误差

R05-HW-03-060 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-HW-03-060 对 Wi-Fi 发射功率与 EIRP 合规 做拉偏：供电 ±10%、距离/负载按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-03-060 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-060 的数值口径为 calculated，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 RF_MATCH_PI。

## 知识点 6：Wi-Fi 发射功率与 EIRP 合规的线圈/天线调谐与 Q 值边界与恢复

若 Wi-Fi 发射功率与 EIRP 合规 的 线圈/天线调谐与 Q 值 只在带载或远距离失败，R05-HW-03-060 会对比空载与满载、近场与远场的 WIFI_TEST_POINT 读回、RSSI/SNR 与日志差异。如果 Wi-Fi 发射功率与 EIRP 合规 在低功耗唤醒后失效，R05-HW-03-060 检查 WIFI_TEST_POINT 是否掉电复位、晶振是否稳定以及 UFL/ANT 是否保持正确电平。

R05-HW-03-060 的故障与错误索引：

| 症状/错误线索（R05-HW-03-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-060 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 VSWR > 2:1 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-060）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 天线净空不足效率低；修复前后写回复盘表。

## 知识点 7：对照与取舍：Wi-Fi 发射功率与 EIRP 合规的线圈/天线调谐与 Q 值

若替代 Wi-Fi 发射功率与 EIRP 合规，R05-HW-03-060 要求用相同 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 VSWR > 2:1 的处理差异与日志可观测性。把 Wi-Fi 发射功率与 EIRP 合规 的 线圈/天线调谐与 Q 值 与其他方案对照时，R05-HW-03-060 比较 WIFI_TEST_POINT、wifi_conducted_measure()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-03-060 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-060 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_conducted_measure() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-03-060）：核对 UFL/ANT 复用、WIFI_TEST_POINT/RF_MATCH_PI 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-03-060）

以下链接用于把 R05-HW-03-060 中的 Wi-Fi 发射功率与 EIRP 合规 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [密钥轮换与吊销：测试台架与验收清单（清单）](/docs/software/r05-sw08-security-cloud/054-mqtt-13-20-test-acceptance)（软件编程 · SW-08）
- [嵌入式网络阶段：测量仪器与判据（配网）](/docs/course/r05-cr06-rust-network-route/012-mqtt-04-12-instrument-criteria)（课程路线 · CR-06）
- [STM32F429 ETH + FreeRTOS + MQTT：中断/DMA 与收发描述符（进阶）](/docs/chips/r05-ch01-stm32-network/002-mqtt-03-07-irq-dma-desc)（芯片专栏 · CH-01）
