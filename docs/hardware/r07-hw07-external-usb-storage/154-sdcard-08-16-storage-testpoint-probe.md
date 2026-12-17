---
category: hardware
description: eMMC 转 SD 适配器与测试的存储测试点与仪器探头：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-197）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/performance
- performance
- platform/bench
- new
title: eMMC 转 SD 适配器与测试：存储测试点与仪器探头（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# eMMC 转 SD 适配器与测试：存储测试点与仪器探头（验收）

> 结论（R07-HW-07-197）：eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 先把 tb_timebase 复位值与 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-HW-07-197 索引：storage-testpoint-probe；存储测试点与仪器探头；验收；eMMC 转 SD 适配器与测试；tb_timebase；tb_current_range；measure_spi_timing；capture_power_loss；CH2/SCK；CH3_falling；probe_ground_loop；babbc80d85c1；校验 efcb4910e65afdc930e26596；指纹 8ecf1af2986ade86c8178d45。 0xefcb4910e65afdc930e26596 0x8ecf1af2986ade86c8178d45 0xbabbc80d85c1 0xefcb4910e65ababbc8。

## 知识点 1：eMMC 转 SD 适配器与测试的存储测试点与仪器探头：验收适用条件（R07-HW-07-197）

R07-HW-07-197 处理 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 时，先核对 eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录，记录对象、固件版本与测试温度。R07-HW-07-197 处理 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 时，把 eMMC 转 SD 适配器与测试 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@50 MHz、25 MB/s、块 512 B。

- 记录号：R07-HW-07-197；对象：eMMC 转 SD 适配器与测试（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录。
- 目标模式：验收；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 同时成立（R07-HW-07-197）。

- R07-HW-07-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 转 SD 适配器与测试（HW-07）：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录 |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-07-197 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage C；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：eMMC 转 SD 适配器与测试的验收版本差异与兼容（R07-HW-07-197）

R07-HW-07-197 面向 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头，用同一组 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。就 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 而言，R07-HW-07-197，把 tb_timebase、tb_current_range 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-07-197 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、8-bit、50 MHz、25 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-197 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-HW-07-197）：核对 CH2/SCK 复用、tb_timebase/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：eMMC 转 SD 适配器与测试故障树与存储测试点与仪器探头错误码（R07-HW-07-197）

就 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 而言，R07-HW-07-197，对比正常与失败现场的 tb_timebase 读回，确认 CH3_falling 计数与事件数一致。按 R07-HW-07-197 的记录，eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头，注入 sample_rate_overflow 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-07-197 的故障与错误索引：

| 症状/错误线索（R07-HW-07-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-197 的边界测试覆盖 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-197）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：存储测试点与仪器探头背后的tb_timebase与64 GB、8-bit、50 MHz、25 MB/s、块 512 B（R07-HW-07-197）

就 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 而言，R07-HW-07-197，用 CH2/SCK 电平变化解释 CH3_falling 触发，再谈上层文件系统或升级策略。R07-HW-07-197 面向 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 probe_ground_loop 的出现条件。

- 平台事实（R07-HW-07-197）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-07-197）：eMMC 转 SD 适配器与测试 须同时核对 CH2/SCK、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-07-197）：8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 64 GB。

- R07-HW-07-197 的公式口径按 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-197 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-197） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，8-bit，50 MHz；带宽与块 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 eMMC 转 SD 适配器与测试 数据手册为准 |

- R07-HW-07-197 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-07-197） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，50 MHz |
| 带宽与块 | 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：eMMC 转 SD 适配器与测试的存储测试点与仪器探头归档与下一步（R07-HW-07-197）

把 eMMC 转 SD 适配器与测试 交接给团队时，R07-HW-07-197 附上接线图、物料清单、固件版本、示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本与 2026-12-17 核验日期。验收记录（R07-HW-07-197）需包含失败用例与恢复时间：eMMC 转 SD 适配器与测试 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-HW-07-197 交付前逐项勾选：
- [ ] 确认 eMMC 转 SD 适配器与测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-07-197 已归档。
- [ ] 核对 R07-HW-07-197 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-197 的 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 64 GB、8-bit、50 MHz、25 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-07-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-197 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-197）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 eMMC 转 SD 适配器与测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：eMMC 转 SD 适配器与测试的存储测试点与仪器探头（R07-HW-07-197）

eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 在 R07-HW-07-197 里，调用 capture_power_loss 并立即读回状态，将结果写入验收记录与归档。若 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头 涉及临界区或写保护，R07-HW-07-197 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R07-HW-07-197）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-07-197 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-HW-07-197 记录 64 GB、8-bit、50 MHz、25 MB/s、块 512 B。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-197）。

- 主代码示例（R07-HW-07-197，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-197 | eMMC 转 SD 适配器与测试 | 存储测试点与仪器探头 | 64 GB、8-bit、50 MHz、25 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH2/SCK irq=CH3_falling；measure_spi_timing / capture_power_loss
echo "case=R07-HW-07-197 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-07-197", "pin", "CH2/SCK", "metric", "64 GB、8-bit、50 MHz、25 MB/s、块 512 B")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-07-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-197 台架/跟踪检查：eMMC 转 SD 适配器与测试 / 存储测试点与仪器探头
# 期望：64 GB、8-bit、50 MHz、25 MB/s、块 512 B；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_current_range 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 64 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-197 batch=HW-07 topic=sdcard pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-07-197：验收 验证中 eMMC 转 SD 适配器与测试 触发“probe_ground_loop”；现场先量 3.3 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 64 GB、8-bit、50 MHz、25 MB/s、块 512 B。

## 知识点 7：台架复核：eMMC 转 SD 适配器与测试的存储测试点与仪器探头（R07-HW-07-197）

在 R07-HW-07-197 中，eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头，对 eMMC 转 SD 适配器与测试 做空载与带载 A/B 对照，确保第二个人能按记录复现。R07-HW-07-197 面向 eMMC 转 SD 适配器与测试 的 存储测试点与仪器探头，连续采样 100 次统计均值与超差次数，结果对着 tb_current_range 与 CH3_falling 计数解释。

- R07-HW-07-197 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，25 MB/s | 512 B 块读 20.48 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | probe_ground_loop | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-197 的数值口径为 calculated，在 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_current_range。

## 交叉链接（R07-HW-07-197）

> 以下链接把 R07-HW-07-197 中的 eMMC 转 SD 适配器与测试 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：copy-on-write 与 Btrfs 快照：写入放大与空间回收/GC（低功耗）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-034)（软件编程 · SW-04）
- [l6–l7 衔接项目：页/扇区/块边界实验（坏块）](/docs/course/r07-cr03-level-guides/020-ota-10-06-page-sector-lab)（课程路线 · CR-03）
- [STM32WL LoRa 存储与 OTA：安全启动/eFuse/签名校验（坏块）](/docs/chips/r07-ch01-stm32-storage/026-ota-12-10-secureboot-efuse-map)（芯片专栏 · CH-01）
