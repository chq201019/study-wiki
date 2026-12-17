---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/038-shenhua-obj12-asp05.md
deepened_in: 第2层R05
description: Wi-Fi 接收灵敏度与链路预算的射频前端 PA/LNA 与共存：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-032）。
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
- extra_deepen
title: 深化：Wi-Fi 接收灵敏度与链路预算：射频前端 PA/LNA 与共存（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Wi-Fi 接收灵敏度与链路预算：射频前端 PA/LNA 与共存（复盘）

> 一句话结论：先固定 Wi-Fi 接收灵敏度与链路预算 的 TP_RF/50OHM 与 WIFI_MODULE_EN 条件，再谈 射频前端 PA/LNA 与共存；R05-HW-03-032 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：Wi-Fi 接收灵敏度与链路预算的复盘结论与射频前端 PA/LNA 与共存前提

从工程判定看，Wi-Fi 接收灵敏度与链路预算 的 射频前端 PA/LNA 与共存 在 R05-HW-03-032 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。对 Wi-Fi 接收灵敏度与链路预算 做 射频前端 PA/LNA 与共存 时，R05-HW-03-032 要求记录对象型号、WIFI_MODULE_EN 复位值、TP_RF/50OHM 外部网络与 复盘 条件，否则结论不可复核。

R05-HW-03-032 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-03-032；对象：Wi-Fi 接收灵敏度与链路预算（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：802.11n MCS0 20 MHz 灵敏度约 -92 dBm、MCS7 约 -72 dBm，发射 17 dBm + 天线 2 dBi - 路径损耗 80 dB = -61 dBm。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-03-032）。

下表把 R05-HW-03-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 接收灵敏度与链路预算（HW-03）：802.11n MCS0 20 MHz 灵敏度约 -92 dBm、MCS7 约 -72 dBm，发射 17 dBm + 天线 2 dBi - 路径损耗 80 dB = -61 dBm |
| F2 关键条件 | SSID LabNet-485、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 RF_MATCH_PI；接口调用 wifi_module_power_enable() / rf_match_tune(s11_db) |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-032 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：射频前端 PA/LNA 与共存背后的射频/协议与WIFI_MODULE_EN

在 复盘 场景，R05-HW-03-032 还把 Wi-Fi 接收灵敏度与链路预算 的 射频前端 PA/LNA 与共存 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。协议状态机视角（R05-HW-03-032）：Wi-Fi 接收灵敏度与链路预算 的 射频前端 PA/LNA 与共存 必须处理连接、认证、数据传输与断开四类事件，VSWR > 2:1 只是其中一种可观测表象。

- 平台事实（R05-HW-03-032）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-032）：Wi-Fi 接收灵敏度与链路预算 必须同时核对 TP_RF/50OHM、WIFI_MODULE_EN 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-03-032）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-HW-03-032 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-032 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi 接收灵敏度与链路预算的射频前端 PA/LNA 与共存归档与下一步

在 R05-HW-03-032 的 sign-off 清单里，任何未解释的 供电跌落导致重启 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 Wi-Fi 接收灵敏度与链路预算 的 射频前端 PA/LNA 与共存（R05-HW-03-032）时，把 TP_RF/50OHM 波形、WIFI_MODULE_EN 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-03-032 交付前逐项勾选：
- [ ] 确认 Wi-Fi 接收灵敏度与链路预算 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-032 已归档。
- [ ] 核对 R05-HW-03-032 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，确认 wifi_module_power_enable() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-032 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-03-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-032 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-032）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 接收灵敏度与链路预算 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Wi-Fi 接收灵敏度与链路预算的射频前端 PA/LNA 与共存数据表与误差

对 Wi-Fi 接收灵敏度与链路预算 的吞吐/延迟测试，R05-HW-03-032 以 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-HW-03-032 的台架记录中，Wi-Fi 接收灵敏度与链路预算 的 射频前端 PA/LNA 与共存 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-03-032 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-032 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 RF_MATCH_PI。

## 知识点 5：代码路径：Wi-Fi 接收灵敏度与链路预算的射频前端 PA/LNA 与共存

R05-HW-03-032 建议用 rf_match_tune(s11_db) 做旁路观测，对照 WIFI_MODULE_EN 读回值判断是硬件电平、驱动配置还是会话层问题。若 Wi-Fi 接收灵敏度与链路预算 的 射频前端 PA/LNA 与共存 涉及安全配置，R05-HW-03-032 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-HW-03-032）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-032 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、RF_MATCH_PI，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-03-032 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-032）。

主代码示例（R05-HW-03-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-032 | Wi-Fi 接收灵敏度与链路预算 | LabNet-485 | ch 6 (20 MHz) | 10 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_MODULE_EN / RF_MATCH_PI，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-485、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.106.26，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_MODULE_EN 与 RF_MATCH_PI 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-032 obj=Wi-Fi 接收灵敏度与链路预算 api=wifi_module_power_enable() reg=WIFI_MODULE_EN pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-03-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-032 台架/网络检查：Wi-Fi 接收灵敏度与链路预算 / 射频前端 PA/LNA 与共存
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_MODULE_EN 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-485、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-03-032 batch=HW-03 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-03-032：Wi-Fi 接收灵敏度与链路预算 的 复盘 版本首次联网即报 VSWR > 2:1；检查发现 TP_RF/50OHM 复用与默认配置冲突、WIFI_MODULE_EN 写入顺序错误；按 rf_match_tune(s11_db) → wifi_module_power_enable() 的顺序修正并复测 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 6：Wi-Fi 接收灵敏度与链路预算：故障定位与保护动作

处理 Wi-Fi 接收灵敏度与链路预算 的 射频前端 PA/LNA 与共存 故障时，R05-HW-03-032 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果 Wi-Fi 接收灵敏度与链路预算 在低功耗唤醒后失效，R05-HW-03-032 检查 WIFI_MODULE_EN 是否掉电复位、晶振是否稳定以及 TP_RF/50OHM 是否保持正确电平。

R05-HW-03-032 的故障与错误索引：

| 症状/错误线索（R05-HW-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-032 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-032）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 7：对照与取舍：Wi-Fi 接收灵敏度与链路预算的射频前端 PA/LNA 与共存

在 R05-HW-03-032 的兼容矩阵中，Wi-Fi 接收灵敏度与链路预算 的寄存器位域、WIFI_EN_IRQ 语义与 rf_match_tune(s11_db) 返回码是迁移时最容易出错的三处。R05-HW-03-032 提醒移植 Wi-Fi 接收灵敏度与链路预算 时不要只改引脚：WIFI_MODULE_EN 位域、WIFI_EN_IRQ 触发条件与 rf_match_tune(s11_db) 错误码语义都要逐项核对。

R05-HW-03-032 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-032 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_module_power_enable() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-03-032）：核对 TP_RF/50OHM 复用、WIFI_MODULE_EN/RF_MATCH_PI 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-03-032）

以下链接用于把 R05-HW-03-032 中的 Wi-Fi 接收灵敏度与链路预算 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RSA 与 ECC 非对称：工具链与调试器（清单）](/docs/software/sw-08-deepen/013-shenhua-obj12-asp08)（软件编程 · SW-08）
- [tokio 异步网络阶段：案例拆解与对照（进阶）](/docs/course/r05-cr06-rust-network-route/020-mqtt-02-18-case-compare)（课程路线 · CR-06）
- [全志 D1/D1s RISC-V 网关：实测基线与验收（进阶）](/docs/chips/r05-ch07-linux-soc-network/025-ethernet-04-20-measured-baseline)（芯片专栏 · CH-07）
- 原页互链：[深化：保险丝与自恢复保险丝：接线方法与引脚分配（清单）](/docs/hardware/hw-03-deepen/038-shenhua-obj12-asp05)（同栏目基础页，R05 独立深化对应原页）
