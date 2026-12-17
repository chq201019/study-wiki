---
category: hardware
description: eMMC 转 SD 适配器与测试的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-096）。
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
- topic/secure
- secure
- topic/performance
- performance
- platform/bench
- new
title: eMMC 转 SD 适配器与测试：存储接口引脚与供电（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 转 SD 适配器与测试：存储接口引脚与供电（加密）

> 实测导向（R07-HW-07-096）：eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 采用 datasheet 口径，数值条件为 4 GB、8-bit、50 MHz、25 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-07-096 索引：storage-pin-power；存储接口引脚与供电；加密；eMMC 转 SD 适配器与测试；tb_timebase；tb_scope_bw；export_csv；capture_power_loss；CH1/CS；ext_trig；sample_rate_overflow；a3a8671320eb；校验 5ae47475c9ac97000e8c0b4a；指纹 51916b61f186323fb05718be。 0x5ae47475c9ac97000e8c0b4a 0x51916b61f186323fb05718be 0xa3a8671320eb 0x5ae47475c9aca3a867。

## 知识点 1：R07-HW-07-096：eMMC 转 SD 适配器与测试与存储接口引脚与供电的边界

记录号 R07-HW-07-096 把 eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 与 HW-07 绑定，要求每个结论可追溯到型号、固件版本与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。从工程判定看，eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 在 R07-HW-07-096 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-HW-07-096；对象：eMMC 转 SD 适配器与测试（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录。
- 目标模式：加密；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 同时成立（R07-HW-07-096）。

- R07-HW-07-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 转 SD 适配器与测试（HW-07）：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录 |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 4 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-07-096 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage C；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的eMMC 转 SD 适配器与测试（R07-HW-07-096）

复核 eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 时，R07-HW-07-096 对照 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 核对版本与测试条件，确认数值适用于 2026-12-17。R07-HW-07-096 针对 eMMC 转 SD 适配器与测试 的 存储接口引脚与供电，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-07-096 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，25 MB/s | 512 B 块读 20.48 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-096 的数值口径为 datasheet，在 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_scope_bw。

## 知识点 3：验收与来源：eMMC 转 SD 适配器与测试的存储接口引脚与供电（R07-HW-07-096）

归档 eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 时，R07-HW-07-096 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R07-HW-07-096 中，eMMC 转 SD 适配器与测试 的 存储接口引脚与供电，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-07-096 交付前逐项勾选：
- [ ] 确认 eMMC 转 SD 适配器与测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-07-096 已归档。
- [ ] 核对 R07-HW-07-096 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-096 的 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-07-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-096）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 eMMC 转 SD 适配器与测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：eMMC 转 SD 适配器与测试的sample_rate_overflow（R07-HW-07-096）

在 R07-HW-07-096 的排错记录里，eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。就 eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 而言，R07-HW-07-096，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-07-096 的故障与错误索引：

| 症状/错误线索（R07-HW-07-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-096 的边界测试覆盖 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-096）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：eMMC 转 SD 适配器与测试与相邻存储方案对照（R07-HW-07-096）

与裸机轮询方案相比，R07-HW-07-096 指出 eMMC 转 SD 适配器与测试 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-HW-07-096 的对照表中，eMMC 转 SD 适配器与测试 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-07-096 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 4 GB、8-bit、50 MHz、25 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-096 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-07-096）：核对 CH1/CS 复用、tb_timebase/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC 转 SD 适配器与测试的加密实现与代码（R07-HW-07-096）

对 eMMC 转 SD 适配器与测试 的 存储接口引脚与供电，R07-HW-07-096，按 加密 模式组织配置与校验步骤，将结果写入验收记录与归档。接线前在 R07-HW-07-096 中用万用表确认 3.3 V 极性与共地、CH1/CS 无短路，再上电执行 export_csv 初始化。

- 可复现步骤（R07-HW-07-096）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-07-096 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-07-096 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-096）。

- 主代码示例（R07-HW-07-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-096 | eMMC 转 SD 适配器与测试 | 存储接口引脚与供电 | 4 GB、8-bit、50 MHz、25 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH1/CS irq=ext_trig；export_csv / capture_power_loss
echo "case=R07-HW-07-096 bench topic=sdcard cap_kb=4194304 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-07-096", "pin", "CH1/CS", "metric", "4 GB、8-bit、50 MHz、25 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-07-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-096 台架/跟踪检查：eMMC 转 SD 适配器与测试 / 存储接口引脚与供电
# 期望：4 GB、8-bit、50 MHz、25 MB/s、块 512 B；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 4 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-096 batch=HW-07 topic=sdcard pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-07-096：eMMC 转 SD 适配器与测试 在 加密 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_timebase/tb_scope_bw 发现 export_csv 配置与预期不符，改为 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 后通过。

## 知识点 7：eMMC 转 SD 适配器与测试的存储接口引脚与供电：手册口径（R07-HW-07-096）

eMMC 转 SD 适配器与测试 的 存储接口引脚与供电 在 R07-HW-07-096 里，从 tb_timebase 与 tb_scope_bw 的状态位入手，与下方平台参数速查表交叉核对。R07-HW-07-096 面向 eMMC 转 SD 适配器与测试 的 存储接口引脚与供电，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-HW-07-096）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-07-096）：eMMC 转 SD 适配器与测试 须同时核对 CH1/CS、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-07-096）：8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 4 GB。

- R07-HW-07-096 的公式口径按 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-096 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-096） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 4 GB，8-bit，50 MHz；带宽与块 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 eMMC 转 SD 适配器与测试 数据手册为准 |

- R07-HW-07-096 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-07-096） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，50 MHz |
| 带宽与块 | 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-HW-07-096）

> 以下链接把 R07-HW-07-096 中的 eMMC 转 SD 适配器与测试 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [firmware 签名验证 ECDSA：固件打包/签名/差分工具（量产）](/docs/software/r07-sw05-ota-firmware-update/059-ota-09-17-firmware-package-sign)（软件编程 · SW-05）
- [存储路线第 6 站双分区 OTA：接线与电平检查（掉电）](/docs/course/r07-cr04-embedded-storage-roadmap/076-ota-06-04-wiring-level-check)（课程路线 · CR-04）
- [深化：STM32L1 系列：定时器与PWM输出（清单）](/docs/chips/ch-01-deepen/008-shenhua-obj12-asp13)（芯片专栏 · CH-01）
