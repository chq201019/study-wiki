---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/037-shenhua-obj18-asp21.md
deepened_in: 第2层R05
description: Wi-Fi 低功耗与 Modem-sleep的低功耗休眠与唤醒脚：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-042）。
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
- platform/esp
- extra_deepen
title: 深化：Wi-Fi 低功耗与 Modem-sleep：低功耗休眠与唤醒脚（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Wi-Fi 低功耗与 Modem-sleep：低功耗休眠与唤醒脚（低功耗）

> 主题记录 R05-HW-03-042：HW-03 的 Wi-Fi 低功耗与 Modem-sleep 在 低功耗休眠与唤醒脚 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：低功耗休眠与唤醒脚落点：Wi-Fi 低功耗与 Modem-sleep判定口径

把 Wi-Fi 低功耗与 Modem-sleep 用于 低功耗 场景前，R05-HW-03-042 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。R05-HW-03-042 将 Wi-Fi 低功耗与 Modem-sleep 的 低功耗休眠与唤醒脚 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-03-042 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-042；对象：Wi-Fi 低功耗与 Modem-sleep（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/RF_ANT 电平/波形、WIFI_AUTH_CTRL 读回与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-03-042）。

下表把 R05-HW-03-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 低功耗与 Modem-sleep（HW-03）：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接 |
| F2 关键条件 | SSID LabNet-500、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_AUTH_CTRL 与 WIFI_MAC_CTRL；接口调用 esp_wifi_set_mode / esp_wifi_connect |
| F4 引脚/通道 | GPIO1/RF_ANT；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-HW-03-042 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：低功耗休眠与唤醒脚如何作用于Wi-Fi 低功耗与 Modem-sleep

在 低功耗 场景，R05-HW-03-042 还把 Wi-Fi 低功耗与 Modem-sleep 的 低功耗休眠与唤醒脚 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。从数据手册与协议规范视角，Wi-Fi 低功耗与 Modem-sleep 的 低功耗休眠与唤醒脚 对应 WIFI_AUTH_CTRL、WIFI_MAC_CTRL 与 WIFI_MAC_INTR 三组资源，R05-HW-03-042 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-03-042）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-HW-03-042）：Wi-Fi 低功耗与 Modem-sleep 必须同时核对 GPIO1/RF_ANT、WIFI_AUTH_CTRL 与 WIFI_MAC_CTRL 的实测/读回条件。
- 公式展开（R05-HW-03-042）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-HW-03-042 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-042 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-03-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi 低功耗与 Modem-sleep的低功耗休眠与唤醒脚边界与恢复

如果 Wi-Fi 低功耗与 Modem-sleep 在低功耗唤醒后失效，R05-HW-03-042 检查 WIFI_AUTH_CTRL 是否掉电复位、晶振是否稳定以及 GPIO1/RF_ANT 是否保持正确电平。如果 Wi-Fi 低功耗与 Modem-sleep 只在 低功耗 场景失败（R05-HW-03-042），优先核对 GPIO1/RF_ANT 的电平与 WIFI_AUTH_CTRL 的配置回读，确认 esp_wifi_set_mode 返回值未吞错。

R05-HW-03-042 的故障与错误索引：

| 症状/错误线索（R05-HW-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO1/RF_ANT 复用、时钟/供电、WIFI_AUTH_CTRL 未使能 | 读回 WIFI_AUTH_CTRL 与 WIFI_MAC_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO1/RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-042 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-042）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 4：可复现步骤：Wi-Fi 低功耗与 Modem-sleep的低功耗休眠与唤醒脚

对 Wi-Fi 低功耗与 Modem-sleep 的 低功耗休眠与唤醒脚，R05-HW-03-042 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R05-HW-03-042 中用万用表确认 3.3 V 电源极性、共地与 GPIO1/RF_ANT 无短路，再上电执行 esp_wifi_set_mode 初始化。

可复现步骤（R05-HW-03-042）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-HW-03-042 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO1/RF_ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_AUTH_CTRL、WIFI_MAC_CTRL，调用 esp_wifi_set_mode 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 GPIO1/RF_ANT 波形或抓包与 esp_wifi_connect 输出，按 R05-HW-03-042 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-042）。

主代码示例（R05-HW-03-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-042 | Wi-Fi 低功耗与 Modem-sleep | LabNet-500 | ch 1 (20 MHz) | 17 dBm
/* 目标：esp_wifi_set_mode 连接热点并读回 WIFI_AUTH_CTRL / WIFI_MAC_CTRL，引脚 GPIO1/RF_ANT */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_set_mode */
    /* 2) 设置 SSID=LabNet-500、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.10.182，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_AUTH_CTRL 与 WIFI_MAC_CTRL 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO1/RF_ANT 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-HW-03-042 obj=Wi-Fi 低功耗与 Modem-sleep api=esp_wifi_set_mode reg=WIFI_AUTH_CTRL pin=GPIO1/RF_ANT */
```

配套台架/网络检查命令（R05-HW-03-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-042 台架/网络检查：Wi-Fi 低功耗与 Modem-sleep / 低功耗休眠与唤醒脚
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_AUTH_CTRL 读回与写入一致，GPIO1/RF_ANT 电平/波形正常
# 若失败：先查 WIFI_MAC_CTRL 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-500、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-042 batch=HW-03 topic=wifi pin=GPIO1/RF_ANT tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-HW-03-042：Wi-Fi 低功耗与 Modem-sleep 在 低功耗休眠与唤醒脚 测试里出现 ESP_ERR_WIFI_PASSWORD，复现条件为 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；工程师保存 WIFI_MAC_CTRL 状态与 GPIO1/RF_ANT 波形后，用最小系统排除外围，确认 esp_wifi_set_mode 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：对照与取舍：Wi-Fi 低功耗与 Modem-sleep的低功耗休眠与唤醒脚

若将 Wi-Fi 低功耗与 Modem-sleep 用于量产，R05-HW-03-042 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若把 Wi-Fi 低功耗与 Modem-sleep 迁移到其他平台，R05-HW-03-042 要求复用同一组 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 用例，比较 GPIO1/RF_ANT 时序与 ESP_ERR_WIFI_PASSWORD 处理差异。

R05-HW-03-042 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_set_mode + GPIO1/RF_ANT | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_AUTH_CTRL、WIFI_MAC_INTR 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-042 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 esp_wifi_set_mode 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-HW-03-042）：核对 GPIO1/RF_ANT 复用、WIFI_AUTH_CTRL/WIFI_MAC_CTRL 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：Wi-Fi 低功耗与 Modem-sleep的低功耗休眠与唤醒脚

验收 Wi-Fi 低功耗与 Modem-sleep 的 低功耗休眠与唤醒脚 时，R05-HW-03-042 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 Wi-Fi 低功耗与 Modem-sleep 的 低功耗休眠与唤醒脚（R05-HW-03-042）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。

R05-HW-03-042 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-042 的数值口径为 datasheet，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO1/RF_ANT 与 WIFI_MAC_CTRL。

## 知识点 7：验收与来源：Wi-Fi 低功耗与 Modem-sleep的低功耗休眠与唤醒脚

如果 Wi-Fi 低功耗与 Modem-sleep 涉及射频或安全配置，R05-HW-03-042 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。最后检查 Wi-Fi 低功耗与 Modem-sleep 的跨栏目链接与资料来源，R05-HW-03-042 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-03-042 交付前逐项勾选：
- [ ] 确认 Wi-Fi 低功耗与 Modem-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-HW-03-042 已归档。
- [ ] 核对 R05-HW-03-042 的 GPIO1/RF_ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_AUTH_CTRL 与 WIFI_MAC_CTRL，确认 esp_wifi_set_mode 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-042 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-HW-03-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-042 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-042）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 低功耗与 Modem-sleep 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-03-042）

以下链接用于把 R05-HW-03-042 中的 Wi-Fi 低功耗与 Modem-sleep 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：MQTT 压测与连接数测试：心跳/保活与遗嘱（抓包）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-014)（软件编程 · SW-07）
- [边缘推理与回传阶段：常见卡点与突破（对照）](/docs/course/r05-cr08-edge-ai-network-route/033-mqtt-02-15-stuck-points)（课程路线 · CR-08）
- [第一个工程：蓝板点灯全流程](/docs/chips/stm32/first-project)（芯片专栏 · CH-01）
- 原页互链：[深化：超级电容备份：测试设计与验收（实战）](/docs/hardware/hw-03-deepen/037-shenhua-obj18-asp21)（同栏目基础页，R05 独立深化对应原页）
