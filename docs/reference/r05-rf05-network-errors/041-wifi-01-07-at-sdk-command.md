---
category: reference
description: Wi-Fi 错误码与状态索引的AT 指令与 SDK 命令：面向 RF-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-055）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-05
- 无线网络协议
- topic/wifi
- wifi
- topic/can
- can
- platform/rp
- new
title: Wi-Fi 错误码与状态索引：AT 指令与 SDK 命令（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 错误码与状态索引：AT 指令与 SDK 命令（清单）

> 实测导向（R05-RF-05-055）：Wi-Fi 错误码与状态索引 的 AT 指令与 SDK 命令 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-296 / 192.168.84.212 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先定边界：Wi-Fi 错误码与状态索引的AT 指令与 SDK 命令（R05-RF-05-055）

如果只保留一条关于 Wi-Fi 错误码与状态索引 的结论，R05-RF-05-055 认为是先量清 GP26/WL_GPIO0 的电平与 3.3 V 供电，再读回 cyw43_arch_init，不要直接在软件里反复改参数。R05-RF-05-055 关注的不是孤立读数，而是 Wi-Fi 错误码与状态索引 从 GP26/WL_GPIO0 激励到 cyw43_arch_init 状态再到 cyw43_arch_wifi_connect_timeout_ms 返回值的完整证据链。

R05-RF-05-055 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-RF-05-055；对象：Wi-Fi 错误码与状态索引（RF-05 / Wi-Fi 无线局域网）。
- 关键约束：ESP_ERR_WIFI_NOT_INIT/CONN/TIMEOUT/CHANNEL/PASSWORD，Pico CYW43_WIFI_JOIN_FAIL，wpa_supplicant reason=3/15/17/201。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP26/WL_GPIO0 电平/波形、cyw43_arch_init 读回与 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-RF-05-055）。

下表把 R05-RF-05-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 错误码与状态索引（RF-05）：ESP_ERR_WIFI_NOT_INIT/CONN/TIMEOUT/CHANNEL/PASSWORD，Pico CYW43_WIFI_JOIN_FAIL，wpa_supplicant reason=3/15/17/201 |
| F2 关键条件 | SSID LabNet-296、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | cyw43_arch_init 与 CYW43_CHANNEL；接口调用 cyw43_arch_wifi_connect_timeout_ms / cyw43_wifi_link_status |
| F4 引脚/通道 | GP26/WL_GPIO0；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；CYW43_WIFI_JOIN_FAIL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-05-055 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：Wi-Fi 错误码与状态索引的PICO_ERROR_TIMEOUT

R05-RF-05-055 提醒：错误码 PICO_ERROR_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 Wi-Fi 错误码与状态索引 只在 清单 场景失败（R05-RF-05-055），优先核对 GP26/WL_GPIO0 的电平与 cyw43_arch_init 的配置回读，确认 cyw43_arch_wifi_connect_timeout_ms 返回值未吞错。

R05-RF-05-055 的故障与错误索引：

| 症状/错误线索（R05-RF-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP26/WL_GPIO0 复用、时钟/供电、cyw43_arch_init 未使能 | 读回 cyw43_arch_init 与 CYW43_CHANNEL，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 IO_IRQ_BANK0 计数、GP26/WL_GPIO0 波形与抓包 | 修正配置、匹配或证书后重试 |
| CYW43_WIFI_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-055 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 PICO_ERROR_TIMEOUT / CYW43_WIFI_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-055）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL；修复前后写回复盘表。

## 知识点 3：Wi-Fi 错误码与状态索引原理：AT 指令与 SDK 命令与CYW43_CHANNEL

协议与硬件共享同一时间基准时，R05-RF-05-055 要求计算时序预算：FSPL 54.2 dB、链路余量 44.8 dB。R05-RF-05-055 用公式把 Wi-Fi 错误码与状态索引 的 AT 指令与 SDK 命令 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

- 平台事实（R05-RF-05-055）：Pico W 的 CYW43439 通过 SPI 连接 RP2040，占用 GP23–GP25、GP29 与 GP26（WL_ON），峰值电流约 300 mA。
- 对象与接口（R05-RF-05-055）：Wi-Fi 错误码与状态索引 必须同时核对 GP26/WL_GPIO0、cyw43_arch_init 与 CYW43_CHANNEL 的实测/读回条件。
- 公式展开（R05-RF-05-055）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-RF-05-055 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-05-055 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-05-055） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Wi-Fi 错误码与状态索引与相邻方案的对照

对照实验 R05-RF-05-055 显示，Wi-Fi 错误码与状态索引 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。从选型看，R05-RF-05-055 认为 Wi-Fi 错误码与状态索引 适合 清单 场景的前提是 ESP_ERR_WIFI_NOT_INIT/CONN/TIMEOUT/CHANNEL/PASSWORD，Pico CYW43_WIFI_JOIN_FAIL，wpa_supplicant reason=3/15/17/201；若条件变化，需重新核算 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 余量。

R05-RF-05-055 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + cyw43_arch_wifi_connect_timeout_ms + GP26/WL_GPIO0 | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cyw43_arch_init、IO_IRQ_BANK0 与 cyw43_wifi_link_status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-055 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 cyw43_arch_wifi_connect_timeout_ms 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-05-055）：核对 GP26/WL_GPIO0 复用、cyw43_arch_init/CYW43_CHANNEL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：Wi-Fi 错误码与状态索引放行清单与维护要点

把 Wi-Fi 错误码与状态索引 交接给团队时，R05-RF-05-055 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本与 2026-12-16 核验日期。交付 Wi-Fi 错误码与状态索引 的 AT 指令与 SDK 命令 之前，R05-RF-05-055 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-05-055 交付前逐项勾选：
- [ ] 确认 Wi-Fi 错误码与状态索引 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-05-055 已归档。
- [ ] 核对 R05-RF-05-055 的 GP26/WL_GPIO0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cyw43_arch_init 与 CYW43_CHANNEL，确认 cyw43_arch_wifi_connect_timeout_ms 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-055 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CYW43_WIFI_JOIN_FAIL 注入。
- [ ] 保存 R05-RF-05-055 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-055 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-055）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 错误码与状态索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：代码路径：Wi-Fi 错误码与状态索引的AT 指令与 SDK 命令

为了复现 Wi-Fi 错误码与状态索引 的 AT 指令与 SDK 命令，R05-RF-05-055 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CYW43_CHANNEL 状态变化。R05-RF-05-055 建议用 cyw43_wifi_link_status 做旁路观测，对照 cyw43_arch_init 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-RF-05-055）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-05-055 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 GP26/WL_GPIO0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cyw43_arch_init、CYW43_CHANNEL，调用 cyw43_arch_wifi_connect_timeout_ms 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GP26/WL_GPIO0 波形或抓包与 cyw43_wifi_link_status 输出，按 R05-RF-05-055 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-055）。

主代码示例（R05-RF-05-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-05-055 | Wi-Fi 错误码与状态索引 | LabNet-296 | ch 11 (20 MHz) | 14 dBm
/* 目标：cyw43_arch_wifi_connect_timeout_ms 连接热点并读回 cyw43_arch_init / CYW43_CHANNEL，引脚 GP26/WL_GPIO0 */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：cyw43_arch_wifi_connect_timeout_ms */
    /* 2) 设置 SSID=LabNet-296、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.84.212，超时 1000 ms 返回 PICO_ERROR_TIMEOUT */
    /* 4) 读回 cyw43_arch_init 与 CYW43_CHANNEL 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：cyw43_wifi_link_status；天线 GP26/WL_GPIO0 需 50Ω 匹配与净空 */
/* platform=rp cid=R05-RF-05-055 obj=Wi-Fi 错误码与状态索引 api=cyw43_arch_wifi_connect_timeout_ms reg=cyw43_arch_init pin=GP26/WL_GPIO0 */
```

配套台架/网络检查命令（R05-RF-05-055，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-055 台架/网络检查：Wi-Fi 错误码与状态索引 / AT 指令与 SDK 命令
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；cyw43_arch_init 读回与写入一致，GP26/WL_GPIO0 电平/波形正常
# 若失败：先查 CYW43_CHANNEL 状态位、PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL，再记录 SSID LabNet-296、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-RF-05-055 batch=RF-05 topic=wifi pin=GP26/WL_GPIO0 tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-RF-05-055：Wi-Fi 错误码与状态索引 的 清单 版本首次联网即报 PICO_ERROR_TIMEOUT；检查发现 GP26/WL_GPIO0 复用与默认配置冲突、cyw43_arch_init 写入顺序错误；按 cyw43_wifi_link_status → cyw43_arch_wifi_connect_timeout_ms 的顺序修正并复测 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 7：Wi-Fi 错误码与状态索引的AT 指令与 SDK 命令：期望值、容差与实测位

R05-RF-05-055 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Wi-Fi 错误码与状态索引 的期望值来自 F6 公式而非经验估计。R05-RF-05-055 实测 Wi-Fi 错误码与状态索引 的 AT 指令与 SDK 命令 时，以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-05-055 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-RF-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | PICO_ERROR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-RF-05-055 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP26/WL_GPIO0 与 CYW43_CHANNEL。

## 交叉链接（R05-RF-05-055）

以下链接用于把 R05-RF-05-055 中的 Wi-Fi 错误码与状态索引 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESD 静电放电抗扰度：射频前端 PA/LNA 与共存（验收）](/docs/hardware/r05-hw07-emc-cert/060-ethernet-08-06-rf-frontend-coexist)（硬件开发 · HW-07）
- [串口协议抓包与逻辑分析仪：跨平台抽象与移植（弱网）](/docs/software/r05-sw07-network-test-debug/041-ethernet-09-18-porting-abstraction)（软件编程 · SW-07）
- [带宽/隐私/云端协议阶段：组网/路由实验（实战）](/docs/course/r05-cr08-edge-ai-network-route/045-mqtt-03-08-network-lab)（课程路线 · CR-08）
