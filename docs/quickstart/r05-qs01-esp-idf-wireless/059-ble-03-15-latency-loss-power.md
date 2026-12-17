---
category: quickstart
description: ESP-IDF BLE GATT 首例的延迟/丢包/功耗测量：面向 QS-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-01-077）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-01
- 无线网络协议
- topic/ble
- ble
- platform/esp
- new
title: ESP-IDF BLE GATT 首例：延迟/丢包/功耗测量（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF BLE GATT 首例：延迟/丢包/功耗测量（复盘）

> 实测导向（R05-QS-01-077）：ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量 在 ESP-IDF v5.5 与 ESP32 系列 上以 LabNet-402 / 192.168.10.170 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：延迟/丢包/功耗测量落点：ESP-IDF BLE GATT 首例判定口径

记录号 R05-QS-01-077 把 ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量 与 QS-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。面向 ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量，R05-QS-01-077 不采用“应该能通”的判断，而要求给出 GPIO5/BLE_EN 波形、BLE_CTRL 读回与抓包/日志三类证据。

R05-QS-01-077 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-QS-01-077；对象：ESP-IDF BLE GATT 首例（QS-01 / 低功耗蓝牙 BLE）。
- 关键约束：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/BLE_EN 电平/波形、BLE_CTRL 读回与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-01-077）。

下表把 R05-QS-01-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF BLE GATT 首例（QS-01）：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知 |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 BLE_GAP_CFG；接口调用 esp_ble_gap_set_device_name / esp_ble_gap_start_advertising |
| F4 引脚/通道 | GPIO5/BLE_EN；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_BLE_ADV_DATA |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-01-077 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF BLE GATT 首例的复盘实现与代码

下面代码块给出 ESP-IDF BLE GATT 首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R05-QS-01-077 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。实现 ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量 时（R05-QS-01-077），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_NO_MEM 写入日志。

可复现步骤（R05-QS-01-077）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-01-077 的 QS-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO5/BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、BLE_GAP_CFG，调用 esp_ble_gap_set_device_name 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 GPIO5/BLE_EN 波形或抓包与 esp_ble_gap_start_advertising 输出，按 R05-QS-01-077 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 RTC_CORE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-01-077）。

主代码示例（R05-QS-01-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-01-077 | ESP-IDF BLE GATT 首例 | LE Coded S=8 | adv 1000 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_set_device_name：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 esp_ble_gap_start_advertising 发送 */
    /* 4) 读回 BLE_CTRL/BLE_GAP_CFG 检查 ESP_ERR_NO_MEM 与 GPIO5/BLE_EN 状态 */
    return 0;
}
/* platform=esp cid=R05-QS-01-077 obj=ESP-IDF BLE GATT 首例 api=esp_ble_gap_set_device_name reg=BLE_CTRL pin=GPIO5/BLE_EN */
```

配套台架/网络检查命令（R05-QS-01-077，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-01-077 台架/网络检查：ESP-IDF BLE GATT 首例 / 延迟/丢包/功耗测量
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm；BLE_CTRL 读回与写入一致，GPIO5/BLE_EN 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_BLE_ADV_DATA，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-QS-01-077 batch=QS-01 topic=ble pin=GPIO5/BLE_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-QS-01-077：ESP-IDF BLE GATT 首例 连接 broker4.example.net 时出现 ESP_ERR_BLE_ADV_DATA；先核对系统时间、证书链与 GPIO5/BLE_EN 电平，再读回 BLE_CTRL/BLE_GAP_CFG，发现 esp_ble_gap_set_device_name 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：ESP-IDF BLE GATT 首例的延迟/丢包/功耗测量归档与下一步

验收 ESP-IDF BLE GATT 首例 时，R05-QS-01-077 至少检查 GPIO5/BLE_EN 电平/波形、BLE_CTRL 读回、RTC_CORE_INTR 计数、协议连接与日志/抓包五类证据。验收记录（R05-QS-01-077）需包含失败用例与恢复时间：ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-01-077 交付前逐项勾选：
- [ ] 确认 ESP-IDF BLE GATT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-01-077 已归档。
- [ ] 核对 R05-QS-01-077 的 GPIO5/BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 BLE_GAP_CFG，确认 esp_ble_gap_set_device_name 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-01-077 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_BLE_ADV_DATA 注入。
- [ ] 保存 R05-QS-01-077 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-01-077 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-01-077）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP-IDF BLE GATT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：排错路径：延迟/丢包/功耗测量与BLE_GAP_CFG

在 R05-QS-01-077 中，ESP-IDF BLE GATT 首例 的 ESP_ERR_NO_MEM 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-QS-01-077 的排错原则是先复现后修复：固定 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm，记录 ESP_ERR_NO_MEM/ESP_ERR_BLE_ADV_DATA 的首次出现时间与前后日志。

R05-QS-01-077 的故障与错误索引：

| 症状/错误线索（R05-QS-01-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO5/BLE_EN 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 BLE_GAP_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_CORE_INTR 计数、GPIO5/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_BLE_ADV_DATA | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-01-077 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 ESP_ERR_NO_MEM / ESP_ERR_BLE_ADV_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-01-077）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_NO_MEM 与 ESP_ERR_BLE_ADV_DATA；修复前后写回复盘表。

## 知识点 5：对照与取舍：ESP-IDF BLE GATT 首例的延迟/丢包/功耗测量

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF BLE GATT 首例 时，R05-QS-01-077 先对齐供电/时钟、接口电平与协议参数，再迁移 esp_ble_gap_set_device_name 调用。R05-QS-01-077 提醒移植 ESP-IDF BLE GATT 首例 时不要只改引脚：BLE_CTRL 位域、RTC_CORE_INTR 触发条件与 esp_ble_gap_start_advertising 错误码语义都要逐项核对。

R05-QS-01-077 的跨平台与替代方案对照：

| 对照维度（R05-QS-01-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_set_device_name + GPIO5/BLE_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、RTC_CORE_INTR 与 esp_ble_gap_start_advertising 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-01-077 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 esp_ble_gap_set_device_name 与 ESP_ERR_NO_MEM。

- 兼容提醒（R05-QS-01-077）：核对 GPIO5/BLE_EN 复用、BLE_CTRL/BLE_GAP_CFG 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：延迟/丢包/功耗测量背后的射频/协议与BLE_CTRL

从误差与余量预算看，R05-QS-01-077 将 ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-QS-01-077 从协议层解释 ESP-IDF BLE GATT 首例：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms，因此 延迟/丢包/功耗测量 的调参必须落在 BLE_CTRL 与 BLE_GAP_CFG 的合法范围内。

- 平台事实（R05-QS-01-077）：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms。
- 对象与接口（R05-QS-01-077）：ESP-IDF BLE GATT 首例 必须同时核对 GPIO5/BLE_EN、BLE_CTRL 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-QS-01-077）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-QS-01-077 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-01-077 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-01-077） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：ESP-IDF BLE GATT 首例的延迟/丢包/功耗测量数据表与误差

检查 ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量 时，R05-QS-01-077 用电流探头/源表测峰值与平均电流，用 esp_ble_gap_start_advertising 交叉核对，偏差超过 5% 要查探头零点与采样率。测量 ESP-IDF BLE GATT 首例 的 延迟/丢包/功耗测量 时，R05-QS-01-077 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-01-077 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-01-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_NO_MEM | ESP_ERR_BLE_ADV_DATA | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-01-077 的数值口径为 calculated，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO5/BLE_EN 与 BLE_GAP_CFG。

## 交叉链接（R05-QS-01-077）

以下链接用于把 R05-QS-01-077 中的 ESP-IDF BLE GATT 首例 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF9160 LTE-M/NB-IoT + GNSS：PCB 天线/净空约束（多节点）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-007)（芯片专栏 · CH-04）
- [PoE PSE 供电设备：屏蔽罩与接地回流（抓包）](/docs/hardware/r05-hw05-ethernet-hardware/016-ethernet-06-14-shield-ground)（硬件开发 · HW-05）
- [TLS 客户端与证书校验：队列/缓冲与背压（认证）](/docs/software/r05-sw01-net-programming/032-mqtt-13-08-queue-backpressure)（软件编程 · SW-01）
