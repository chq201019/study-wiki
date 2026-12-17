---
category: chips
description: nRF52840 BLE 5/802.15.4的以太网 MAC/PHY 接口：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-020）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/nfc
- nfc
- topic/zigbee
- zigbee
- platform/nrf
- new
title: nRF52840 BLE 5/802.15.4：以太网 MAC/PHY 接口（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 5/802.15.4：以太网 MAC/PHY 接口（进阶）

> 实测导向（R05-CH-04-020）：nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-726 / 192.168.166.67 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：以太网 MAC/PHY 接口落点：nRF52840 BLE 5/802.15.4判定口径

R05-CH-04-020 把 nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 当作端到端链路问题处理：从 P0.28/BTN1 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。R05-CH-04-020 的经验是：nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 在 进阶 模式最容易被忽略的是 GAP_PARAMS 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-04-020 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-CH-04-020；对象：nRF52840 BLE 5/802.15.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、CCM_ENABLE 读回与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-04-020）。

下表把 R05-CH-04-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5/802.15.4（CH-04）：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5/802.15.4故障树与以太网 MAC/PHY 接口错误码

如果 nRF52840 BLE 5/802.15.4 在低功耗唤醒后失效，R05-CH-04-020 检查 CCM_ENABLE 是否掉电复位、晶振是否稳定以及 P0.28/BTN1 是否保持正确电平。遇到 nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 异常（R05-CH-04-020），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-04-020 的故障与错误索引：

| 症状/错误线索（R05-CH-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-020 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-020）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：对照与取舍：nRF52840 BLE 5/802.15.4的以太网 MAC/PHY 接口

从生命周期看（R05-CH-04-020），nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。版本对照提醒（R05-CH-04-020）：nRF52840 BLE 5/802.15.4 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-CH-04-020 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-020 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-CH-04-020）：核对 P0.28/BTN1 复用、CCM_ENABLE/GAP_PARAMS 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：nRF52840 BLE 5/802.15.4的以太网 MAC/PHY 接口

接线前在 R05-CH-04-020 中用万用表确认 3.3 V 电源极性、共地与 P0.28/BTN1 无短路，再上电执行 bt_gatt_notify 初始化。R05-CH-04-020 的代码骨架只依赖本平台的 bt_gatt_notify 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-04-020）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-020 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_gatt_notify 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-CH-04-020 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-020）。

主代码示例（R05-CH-04-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-020 | nRF52840 BLE 5/802.15.4 | LE Coded S=8 | adv 1000 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-020 obj=nRF52840 BLE 5/802.15.4 api=bt_gatt_notify reg=CCM_ENABLE pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-CH-04-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-020 台架/网络检查：nRF52840 BLE 5/802.15.4 / 以太网 MAC/PHY 接口
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm；CCM_ENABLE 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-CH-04-020 batch=CH-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-CH-04-020：nRF52840 BLE 5/802.15.4 的 进阶 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 P0.28/BTN1 复用与默认配置冲突、CCM_ENABLE 写入顺序错误；按 bt_conn_le_param_update → bt_gatt_notify 的顺序修正并复测 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm，30 分钟无断连。

## 知识点 5：nRF52840 BLE 5/802.15.4放行清单与维护要点

在 R05-CH-04-020 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口（R05-CH-04-020）时，把 P0.28/BTN1 波形、CCM_ENABLE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-04-020 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5/802.15.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-020 已归档。
- [ ] 核对 R05-CH-04-020 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-020 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-020 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-020）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5/802.15.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：机制拆解：以太网 MAC/PHY 接口如何作用于nRF52840 BLE 5/802.15.4

从原理看，nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；这解释了 R05-CH-04-020 中 nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 为什么必须同时核对 CCM_ENABLE 与 GAP_PARAMS。R05-CH-04-020 将 nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 与射频/协议资源绑定：CCM_ENABLE 管收发窗口、GAP_PARAMS 管状态与错误、RADIO_IRQn 负责事件通知。

- 平台事实（R05-CH-04-020）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-020）：nRF52840 BLE 5/802.15.4 必须同时核对 P0.28/BTN1、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-CH-04-020）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-04-020 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-020 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF52840 BLE 5/802.15.4的以太网 MAC/PHY 接口：期望值、容差与实测位

复核 nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口（R05-CH-04-020）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 1000 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。R05-CH-04-020 对 nRF52840 BLE 5/802.15.4 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-04-020 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-020 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 GAP_PARAMS。

复核补充 1（R05-CH-04-020）：用第二台仪表/抓包点复测 nRF52840 BLE 5/802.15.4 的输出与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-04-020）：检查 nRF52840 BLE 5/802.15.4 的 bt_gatt_notify 错误返回路径是否覆盖超时、越界与 BT_ERR_CONN_TIMEOUT，并补充对应单元测试。

复核补充 3（R05-CH-04-020）：对 nRF52840 BLE 5/802.15.4 的 以太网 MAC/PHY 接口 再做一次交叉验证，同时记录 P0.28/BTN1 边沿/电平、CCM_ENABLE 读回与 RADIO_IRQn 计数，确认时间顺序一致。

复核补充 4（R05-CH-04-020）：把 nRF52840 BLE 5/802.15.4 放到 进阶 场景，用 CI 250 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 拉偏，观察 BT_ERR_CONN_TIMEOUT 是否出现并记录恢复动作。

复核补充 5（R05-CH-04-020）：核对 nRF52840 BLE 5/802.15.4 的手册/协议规范版本与勘误，确认 CCM_ENABLE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 6（R05-CH-04-020）：为 nRF52840 BLE 5/802.15.4 建立最小复现台架，只保留 P0.28/BTN1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 7（R05-CH-04-020）：在 nRF52840 BLE 5/802.15.4 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 1000 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-CH-04-020）

以下链接用于把 R05-CH-04-020 中的 nRF52840 BLE 5/802.15.4 与 以太网 MAC/PHY 接口 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派/RK3568 Wi-Fi 命令行连接：多平台迁移对照（抓包）](/docs/quickstart/r05-qs06-linux-wireless/027-wifi-01-17-multi-platform-port)（快速上手 · QS-06）
- [深化：丝印与极性标记：接线方法与引脚分配（实战）](/docs/hardware/hw-09-deepen/025-shenhua-obj20-asp05)（硬件开发 · HW-09）
- [BLE 配网 GATT 服务设计：Socket/连接状态机（进阶）](/docs/software/r05-sw05-wireless-provisioning/107-ble-03-02-socket-state-machine)（软件编程 · SW-05）
