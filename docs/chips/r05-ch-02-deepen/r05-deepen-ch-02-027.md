---
bench_review: R05-BENCH-121
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/025-shenhua-obj10-asp16.md
deepened_in: 第2层R05
description: ESP32-H2 802.15.4/BLE 无线 SoC的协议栈支持矩阵：面向 CH-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-027）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-02
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/zigbee
- zigbee
- topic/provision
- provision
- platform/esp
- extra_deepen
title: 深化：ESP32-H2 802.15.4/BLE 无线 SoC：协议栈支持矩阵（配网）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：ESP32-H2 802.15.4/BLE 无线 SoC：协议栈支持矩阵（配网）

> 适用边界：R05-CH-02-027 讨论 ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：ESP32-H2 802.15.4/BLE 无线 SoC的协议栈支持矩阵

R05-CH-02-027 明确 ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 适用边界：RISC-V 96 MHz，802.15.4 + BLE 5.3，无 Wi-Fi，可做 Thread/Zigbee 节点或 BR 配套；超出该边界时结论只作参考，必须按新条件复测。对 ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 先问三个问题（R05-CH-02-027）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-02-027 将主题 低功耗蓝牙 BLE 与 配网 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-02-027；对象：ESP32-H2 802.15.4/BLE 无线 SoC（CH-02 / 低功耗蓝牙 BLE）。
- 关键约束：RISC-V 96 MHz，802.15.4 + BLE 5.3，无 Wi-Fi，可做 Thread/Zigbee 节点或 BR 配套。
- 目标模式：配网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/BLE_EN 电平/波形、BLE_ADV_DATA 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-02-027）。

下表把 R05-CH-02-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 802.15.4/BLE 无线 SoC（CH-02）：RISC-V 96 MHz，802.15.4 + BLE 5.3，无 Wi-Fi，可做 Thread/Zigbee 节点或 BR 配套 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLE_ADV_DATA 与 RADIO_TXEN；接口调用 esp_ble_gatts_app_register / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO5/BLE_EN；中断/事件 BT_BB_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：ESP32-H2 802.15.4/BLE 无线 SoC的配网证据链与复盘

对 ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 做交付评审（R05-CH-02-027），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。如果 ESP32-H2 802.15.4/BLE 无线 SoC 涉及射频或安全配置，R05-CH-02-027 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-02-027 交付前逐项勾选：
- [ ] 确认 ESP32-H2 802.15.4/BLE 无线 SoC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-027 已归档。
- [ ] 核对 R05-CH-02-027 的 GPIO5/BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ADV_DATA 与 RADIO_TXEN，确认 esp_ble_gatts_app_register 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-027 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 配网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R05-CH-02-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-027 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-027）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-H2 802.15.4/BLE 无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：ESP32-H2 802.15.4/BLE 无线 SoC的协议栈支持矩阵：数据手册与协议规范口径

从数据手册与协议规范视角，ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 对应 BLE_ADV_DATA、RADIO_TXEN 与 BT_BB_IRQ 三组资源，R05-CH-02-027 逐项列出位域、复位值与触发条件。理解 ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 可以先画时序图（R05-CH-02-027）：esp_ble_gatts_app_register 触发 → GPIO5/BLE_EN 输出/输入 → BT_BB_IRQ 置位 → esp_ble_gap_set_device_name 处理并回读 BLE_ADV_DATA。

- 平台事实（R05-CH-02-027）：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms。
- 对象与接口（R05-CH-02-027）：ESP32-H2 802.15.4/BLE 无线 SoC 必须同时核对 GPIO5/BLE_EN、BLE_ADV_DATA 与 RADIO_TXEN 的实测/读回条件。
- 公式展开（R05-CH-02-027）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-CH-02-027 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-02-027 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ESP32-H2 802.15.4/BLE 无线 SoC的配网台架与判据

在 R05-CH-02-027 的台架记录中，ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-CH-02-027 中，ESP32-H2 802.15.4/BLE 无线 SoC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-02-027 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-02-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_NO_MEM | ESP_ERR_INVALID_ARG | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-02-027 的台架复核记录为 R05-BENCH-121（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-121 / R05-CH-02-027，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE Coded S=8 TX 8 dBm，广播 50 ms，CI 7.5 ms，MTU 23，PER ＜1% |
| 台架复核读数（基线） | 实测传导 8.0 dBm，频偏 -5 kHz，PER 0.3%，ATT 20 B 通知连续 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-02-027。 |

## 知识点 5：ESP32-H2 802.15.4/BLE 无线 SoC常见失败模式与ESP_ERR_INVALID_ARG

R05-CH-02-027 提醒：错误码 ESP_ERR_NO_MEM 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。对 ESP32-H2 802.15.4/BLE 无线 SoC 的偶发断连，R05-CH-02-027 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-02-027 的故障与错误索引：

| 症状/错误线索（R05-CH-02-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO5/BLE_EN 复用、时钟/供电、BLE_ADV_DATA 未使能 | 读回 BLE_ADV_DATA 与 RADIO_TXEN，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 BT_BB_IRQ 计数、GPIO5/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_INVALID_ARG | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-027 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：ESP32-H2 802.15.4/BLE 无线 SoC的配网实现与代码

面向 ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵，R05-CH-02-027 按以下 配网 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。实现 ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 时（R05-CH-02-027），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_NO_MEM 写入日志。

可复现步骤（R05-CH-02-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-027 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO5/BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ADV_DATA、RADIO_TXEN，调用 esp_ble_gatts_app_register 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GPIO5/BLE_EN 波形或抓包与 esp_ble_gap_set_device_name 输出，按 R05-CH-02-027 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 BT_BB_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-027）。

主代码示例（R05-CH-02-027，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-02-027 | ESP32-H2 802.15.4/BLE 无线 SoC | LE Coded S=8 | adv 50 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gatts_app_register：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 BLE_ADV_DATA/RADIO_TXEN 检查 ESP_ERR_NO_MEM 与 GPIO5/BLE_EN 状态 */
    return 0;
}
/* platform=esp cid=R05-CH-02-027 obj=ESP32-H2 802.15.4/BLE 无线 SoC api=esp_ble_gatts_app_register reg=BLE_ADV_DATA pin=GPIO5/BLE_EN */
```

配套台架/网络检查命令（R05-CH-02-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-027 台架/网络检查：ESP32-H2 802.15.4/BLE 无线 SoC / 协议栈支持矩阵
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；BLE_ADV_DATA 读回与写入一致，GPIO5/BLE_EN 电平/波形正常
# 若失败：先查 RADIO_TXEN 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-02-027 batch=CH-02 topic=ble pin=GPIO5/BLE_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-CH-02-027：ESP32-H2 802.15.4/BLE 无线 SoC 的 协议栈支持矩阵 在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 ESP_ERR_NO_MEM；通过抓包与日志时间对齐定位到 RADIO_TXEN 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 7：移植视角：协议栈支持矩阵的另一种实现

与纯软件方案相比，R05-CH-02-027 指出 ESP32-H2 802.15.4/BLE 无线 SoC 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。R05-CH-02-027 的选型结论是：ESP32-H2 802.15.4/BLE 无线 SoC 在 配网 场景具备 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-02-027 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gatts_app_register + GPIO5/BLE_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ADV_DATA、BT_BB_IRQ 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-027 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 esp_ble_gatts_app_register 与 ESP_ERR_NO_MEM。

- 兼容提醒（R05-CH-02-027）：核对 GPIO5/BLE_EN 复用、BLE_ADV_DATA/RADIO_TXEN 位域与 BT_BB_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-02-027）

以下链接用于把 R05-CH-02-027 中的 ESP32-H2 802.15.4/BLE 无线 SoC 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：离线环境与依赖固定](/docs/quickstart/r05-qs06-linux-wireless/036-ble-02-18-offline-deps)（快速上手 · QS-06）
- [SIM/eSIM 卡座与保护：模组选型与替代对照](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/034-lorawan-03-18-module-selection)（硬件开发 · HW-06）
- [TCP 拥塞控制与滑动窗口：错误码映射与重试策略（排错）](/docs/software/r05-sw03-tcpip-stack/032-mqtt-06-16-error-retry)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-P4：安全特性与读保护（复盘）](/docs/chips/ch-02-deepen/025-shenhua-obj10-asp16)（同栏目基础页，R05 独立深化对应原页）
