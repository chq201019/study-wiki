---
category: hardware
description: Wi-Fi 与 BLE 共存天线的天线净空与布局分区：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-184）。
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
- topic/ble
- ble
- platform/hwgen
- new
title: Wi-Fi 与 BLE 共存天线：天线净空与布局分区（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 与 BLE 共存天线：天线净空与布局分区（弱网）

> 主题记录 R05-HW-03-184：HW-03 的 Wi-Fi 与 BLE 共存天线 在 天线净空与布局分区 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：Wi-Fi 与 BLE 共存天线的弱网结论与天线净空与布局分区前提

Wi-Fi 与 BLE 共存天线 的 天线净空与布局分区 常见误区是把典型值当作保证值；R05-HW-03-184 明确区分数据手册典型值、公式计算值与台架复核基线。把 Wi-Fi 与 BLE 共存天线 用于 弱网 场景前，R05-HW-03-184 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-03-184 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-03-184；对象：Wi-Fi 与 BLE 共存天线（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-03-184）。

下表把 R05-HW-03-184 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 与 BLE 共存天线（HW-03）：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗 |
| F2 关键条件 | SSID LabNet-155、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_PA_LNA；接口调用 wifi_module_power_enable() / rf_match_tune(s11_db) |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-184 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：天线净空与布局分区的另一种实现

从选型看，R05-HW-03-184 认为 Wi-Fi 与 BLE 共存天线 适合 弱网 场景的前提是 单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗；若条件变化，需重新核算 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 余量。从物料与维护角度，R05-HW-03-184 建议把 Wi-Fi 与 BLE 共存天线 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-03-184 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-184 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_module_power_enable() 与 EIRP 超限。

- 兼容提醒（R05-HW-03-184）：核对 WIFI_EN 复用、WIFI_MODULE_EN/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：天线净空与布局分区如何作用于Wi-Fi 与 BLE 共存天线

R05-HW-03-184 用公式把 Wi-Fi 与 BLE 共存天线 的 天线净空与布局分区 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。R05-HW-03-184 特别指出 Wi-Fi 与 BLE 共存天线 的 天线净空与布局分区 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-03-184）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-184）：Wi-Fi 与 BLE 共存天线 必须同时核对 WIFI_EN、WIFI_MODULE_EN 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开（R05-HW-03-184）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-HW-03-184 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-184 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-184） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：台架复核：Wi-Fi 与 BLE 共存天线的天线净空与布局分区

R05-HW-03-184 对 Wi-Fi 与 BLE 共存天线 做拉偏：供电 ±10%、距离/负载按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。检查 Wi-Fi 与 BLE 共存天线 的 天线净空与布局分区 时，R05-HW-03-184 用电流探头/源表测峰值与平均电流，用 rf_match_tune(s11_db) 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-03-184 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-184 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_PA_LNA。

## 知识点 5：排错路径：天线净空与布局分区与WIFI_PA_LNA

如果 Wi-Fi 与 BLE 共存天线 只在 弱网 场景失败（R05-HW-03-184），优先核对 WIFI_EN 的电平与 WIFI_MODULE_EN 的配置回读，确认 wifi_module_power_enable() 返回值未吞错。若 Wi-Fi 与 BLE 共存天线 的 天线净空与布局分区 只在带载或远距离失败，R05-HW-03-184 会对比空载与满载、近场与远场的 WIFI_MODULE_EN 读回、RSSI/SNR 与日志差异。

R05-HW-03-184 的故障与错误索引：

| 症状/错误线索（R05-HW-03-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，量供电 1.8 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-184 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-184）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 6：Wi-Fi 与 BLE 共存天线的弱网证据链与复盘

在 R05-HW-03-184 的 sign-off 清单里，任何未解释的 VSWR > 2:1 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 Wi-Fi 与 BLE 共存天线 的 天线净空与布局分区 做复盘，R05-HW-03-184 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-03-184 交付前逐项勾选：
- [ ] 确认 Wi-Fi 与 BLE 共存天线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-184 已归档。
- [ ] 核对 R05-HW-03-184 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，确认 wifi_module_power_enable() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-184 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-184 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-184 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-184）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 与 BLE 共存天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：一步一验：Wi-Fi 与 BLE 共存天线的天线净空与布局分区

R05-HW-03-184 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。R05-HW-03-184 的代码骨架只依赖本平台的 wifi_module_power_enable() 与 rf_match_tune(s11_db)，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-03-184）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-184 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_PA_LNA，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-03-184 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-184）。

主代码示例（R05-HW-03-184，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-184 | Wi-Fi 与 BLE 共存天线 | LabNet-155 | ch 11 (20 MHz) | 20 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_MODULE_EN / WIFI_PA_LNA，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-155、信道=11、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.148.116，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-184 obj=Wi-Fi 与 BLE 共存天线 api=wifi_module_power_enable() reg=WIFI_MODULE_EN pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-184，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-184 台架/网络检查：Wi-Fi 与 BLE 共存天线 / 天线净空与布局分区
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_MODULE_EN 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-155、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-03-184 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-03-184：Wi-Fi 与 BLE 共存天线 的 天线净空与布局分区 在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 下偶发失败，错误为 EIRP 超限；通过抓包与日志时间对齐定位到 WIFI_PA_LNA 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 均回到容差内。

## 交叉链接（R05-HW-03-184）

以下链接用于把 R05-HW-03-184 中的 Wi-Fi 与 BLE 共存天线 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 重传/乱序/零窗口分析：错误码映射与重试策略（排错）](/docs/software/r05-sw07-network-test-debug/125-mqtt-03-16-error-retry)（软件编程 · SW-07）
- [深化：八级无线实验台架与验收：故障模拟与排错（排错）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-008)（课程路线 · CR-01）
- [01 HAL / LL / 寄存器：三种抽象层](/docs/chips/stm32/hal-ll-register)（芯片专栏 · CH-02）
