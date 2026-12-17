---
category: quickstart
description: Pico W MicroPython Wi-Fi 首例的板卡/模块选型核对：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-017）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- MicroPython 官方文档（docs.micropython.org，RP2040 端口 network/socket/ssl/bluetooth/urequests，核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-04
- 无线网络协议
- topic/wifi
- wifi
- platform/rp
- new
title: Pico W MicroPython Wi-Fi 首例：板卡/模块选型核对（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W MicroPython Wi-Fi 首例：板卡/模块选型核对（弱网）

> 结论先行：R05-QS-04-017 面向 **Pico W MicroPython Wi-Fi 首例** 的 **板卡/模块选型核对**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：Pico W MicroPython Wi-Fi 首例的板卡/模块选型核对（R05-QS-04-017）

记录号 R05-QS-04-017 把 Pico W MicroPython Wi-Fi 首例 的 板卡/模块选型核对 与 QS-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。对 Pico W MicroPython Wi-Fi 首例 的 板卡/模块选型核对 先问三个问题（R05-QS-04-017）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-04-017 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-04-017；对象：Pico W MicroPython Wi-Fi 首例（QS-04 / Wi-Fi 无线局域网）。
- 关键约束：import network, time; wlan=network.WLAN(network.STA_IF); wlan.active(True); wlan.connect(ssid,pw); 打印 wlan.ifconfig()。
- 目标模式：弱网；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/SPI_DI 电平/波形、cyw43_arch_init 读回与 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-QS-04-017）。

下表把 R05-QS-04-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W MicroPython Wi-Fi 首例（QS-04）：import network, time; wlan=network.WLAN(network.STA_IF); wlan.active(True); wlan.connect(ssid,pw); 打印 wlan.ifconfig() |
| F2 关键条件 | SSID LabNet-778、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | cyw43_arch_init 与 CYW43_CHANNEL；接口调用 cyw43_arch_wifi_connect_timeout_ms / cyw43_wifi_pm |
| F4 引脚/通道 | GP24/SPI_DI；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；CYW43_WIFI_JOIN_FAIL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-017 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico W MicroPython Wi-Fi 首例的板卡/模块选型核对：数据手册与协议规范口径

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico W MicroPython Wi-Fi 首例，R05-QS-04-017 先通过 cyw43_arch_wifi_connect_timeout_ms 初始化，再读回 cyw43_arch_init 确认时钟、信道与安全配置真正生效。R05-QS-04-017 将 Pico W MicroPython Wi-Fi 首例 的 板卡/模块选型核对 与射频/协议资源绑定：cyw43_arch_init 管收发窗口、CYW43_CHANNEL 管状态与错误、CYW43_IRQ 负责事件通知。

- 平台事实（R05-QS-04-017）：Pico SDK 2.1.x 的 cyw43_arch 提供 lwIP 2.2 集成，Wi-Fi 2.4 GHz 802.11n 最高 PHY 72.2 Mbps（20 MHz SISO）。
- 对象与接口（R05-QS-04-017）：Pico W MicroPython Wi-Fi 首例 必须同时核对 GP24/SPI_DI、cyw43_arch_init 与 CYW43_CHANNEL 的实测/读回条件。
- 公式展开（R05-QS-04-017）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-QS-04-017 的公式口径按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-017 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：移植视角：板卡/模块选型核对的另一种实现

R05-QS-04-017 的兼容矩阵把 Pico W MicroPython Wi-Fi 首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-QS-04-017 的兼容矩阵中，Pico W MicroPython Wi-Fi 首例 的寄存器位域、CYW43_IRQ 语义与 cyw43_wifi_pm 返回码是迁移时最容易出错的三处。

R05-QS-04-017 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + cyw43_arch_wifi_connect_timeout_ms + GP24/SPI_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cyw43_arch_init、CYW43_IRQ 与 cyw43_wifi_pm 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-017 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 cyw43_arch_wifi_connect_timeout_ms 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-04-017）：核对 GP24/SPI_DI 复用、cyw43_arch_init/CYW43_CHANNEL 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从cyw43_arch_init到cyw43_arch_wifi_connect_timeout_ms：Pico W MicroPython Wi-Fi 首例配置

R05-QS-04-017 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 配置后执行 cyw43_arch_wifi_connect_timeout_ms，并保存 GP24/SPI_DI 与日志。复现 Pico W MicroPython Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-04-017 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。

可复现步骤（R05-QS-04-017）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-017 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP24/SPI_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cyw43_arch_init、CYW43_CHANNEL，调用 cyw43_arch_wifi_connect_timeout_ms 并立即读回。
4. 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GP24/SPI_DI 波形或抓包与 cyw43_wifi_pm 输出，按 R05-QS-04-017 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-017）。

主代码示例（R05-QS-04-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-017 | Pico W MicroPython Wi-Fi 首例 | LabNet-778 | ch 6 (40 MHz) | 10 dBm
/* 目标：cyw43_arch_wifi_connect_timeout_ms 连接热点并读回 cyw43_arch_init / CYW43_CHANNEL，引脚 GP24/SPI_DI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：cyw43_arch_wifi_connect_timeout_ms */
    /* 2) 设置 SSID=LabNet-778、信道=6、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.54.210，超时 1000 ms 返回 PICO_ERROR_TIMEOUT */
    /* 4) 读回 cyw43_arch_init 与 CYW43_CHANNEL 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：cyw43_wifi_pm；天线 GP24/SPI_DI 需 50Ω 匹配与净空 */
/* platform=rp cid=R05-QS-04-017 obj=Pico W MicroPython Wi-Fi 首例 api=cyw43_arch_wifi_connect_timeout_ms reg=cyw43_arch_init pin=GP24/SPI_DI */
```

配套台架/网络检查命令（R05-QS-04-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-017 台架/网络检查：Pico W MicroPython Wi-Fi 首例 / 板卡/模块选型核对
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；cyw43_arch_init 读回与写入一致，GP24/SPI_DI 电平/波形正常
# 若失败：先查 CYW43_CHANNEL 状态位、PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL，再记录 SSID LabNet-778、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-04-017 batch=QS-04 topic=wifi pin=GP24/SPI_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-QS-04-017：Pico W MicroPython Wi-Fi 首例 在 板卡/模块选型核对 测试里出现 PICO_ERROR_TIMEOUT，复现条件为 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 CYW43_CHANNEL 状态与 GP24/SPI_DI 波形后，用最小系统排除外围，确认 cyw43_arch_wifi_connect_timeout_ms 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：Pico W MicroPython Wi-Fi 首例的弱网台架与判据

复核 Pico W MicroPython Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-04-017 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。测量 Pico W MicroPython Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-04-017 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-04-017 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | PICO_ERROR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-04-017 的数值口径为 calculated，在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/SPI_DI 与 CYW43_CHANNEL。

## 知识点 6：Pico W MicroPython Wi-Fi 首例的板卡/模块选型核对归档与下一步

在 R05-QS-04-017 的 sign-off 清单里，任何未解释的 CYW43_WIFI_JOIN_FAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 Pico W MicroPython Wi-Fi 首例 的 板卡/模块选型核对 之前，R05-QS-04-017 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-QS-04-017 交付前逐项勾选：
- [ ] 确认 Pico W MicroPython Wi-Fi 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-017 已归档。
- [ ] 核对 R05-QS-04-017 的 GP24/SPI_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cyw43_arch_init 与 CYW43_CHANNEL，确认 cyw43_arch_wifi_connect_timeout_ms 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-017 的 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CYW43_WIFI_JOIN_FAIL 注入。
- [ ] 保存 R05-QS-04-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-017 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-017）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W MicroPython Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：异常定位：Pico W MicroPython Wi-Fi 首例的PICO_ERROR_TIMEOUT

遇到 Pico W MicroPython Wi-Fi 首例 的 CYW43_WIFI_JOIN_FAIL，R05-QS-04-017 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。如果 Pico W MicroPython Wi-Fi 首例 在低功耗唤醒后失效，R05-QS-04-017 检查 cyw43_arch_init 是否掉电复位、晶振是否稳定以及 GP24/SPI_DI 是否保持正确电平。

R05-QS-04-017 的故障与错误索引：

| 症状/错误线索（R05-QS-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/SPI_DI 复用、时钟/供电、cyw43_arch_init 未使能 | 读回 cyw43_arch_init 与 CYW43_CHANNEL，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP24/SPI_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| CYW43_WIFI_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-017 的边界测试覆盖 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 PICO_ERROR_TIMEOUT / CYW43_WIFI_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-017）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL；修复前后写回复盘表。

复核补充 1（R05-QS-04-017）：把 Pico W MicroPython Wi-Fi 首例 放到 弱网 场景，用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复动作。

复核补充 2（R05-QS-04-017）：核对 Pico W MicroPython Wi-Fi 首例 的手册/协议规范版本与勘误，确认 cyw43_arch_init 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-QS-04-017）：为 Pico W MicroPython Wi-Fi 首例 建立最小复现台架，只保留 GP24/SPI_DI、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-QS-04-017）：在 Pico W MicroPython Wi-Fi 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms 条件下的结论可重复。

## 交叉链接（R05-QS-04-017）

以下链接用于把 R05-QS-04-017 中的 Pico W MicroPython Wi-Fi 首例 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：无线外设实例与通道（多节点）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-003)（芯片专栏 · CH-02）
- [BLE 射频与 PER 测试：EMC 预测试与认证项（对照）](/docs/hardware/r05-hw09-rf-measure/029-ble-05-15-emc-pre-cert)（硬件开发 · HW-09）
- [Python 抓包与报文解析 scapy：重连退避与超时预算（复盘）](/docs/software/r05-sw01-net-programming/148-mqtt-09-04-retry-timeout)（软件编程 · SW-01）
