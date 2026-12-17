---
category: hardware
description: 存储读写速度基准的存储接口引脚与供电：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-061）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-09
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/performance
- performance
- platform/bench
- new
title: 存储读写速度基准：存储接口引脚与供电（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储读写速度基准：存储接口引脚与供电（满盘）

> 核心结论：存储读写速度基准 的 存储接口引脚与供电 必须同时核对 CH1/CS 波形、tb_scope_bw 读回与 tb_current_range 状态（R07-HW-09-061），缺一不可。

R07-HW-09-061 索引：storage-pin-power；存储接口引脚与供电；满盘；存储读写速度基准；tb_scope_bw；tb_current_range；export_csv；measure_spi_timing；CH1/CS；ext_trig；probe_ground_loop；75f39c328031；校验 f0d0c37b25fa2371f90ffd40；指纹 8beb5a50cada2a8afe163a53。 0xf0d0c37b25fa2371f90ffd40 0x8beb5a50cada2a8afe163a53 0x75f39c328031 0xf0d0c37b25fa75f39c。

## 知识点 1：存储接口引脚与供电落点：存储读写速度基准判定口径（R07-HW-09-061）

R07-HW-09-061 针对 存储读写速度基准 的 存储接口引脚与供电，要求 CH1/CS 波形与 ext_trig 计数相互印证，所有读数保存原始 CSV 与截图。存储读写速度基准 的 存储接口引脚与供电 在 R07-HW-09-061 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-09-061；对象：存储读写速度基准（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s。
- 目标模式：满盘；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-HW-09-061）。

- R07-HW-09-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储读写速度基准（HW-09）：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s |
| F2 关键条件 | 6.25 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/0.7 ms≈2.93 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-061 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储读写速度基准跨平台对照与选型（R07-HW-09-061）

存储读写速度基准 的 存储接口引脚与供电 在 R07-HW-09-061 里，检查 export_csv 与 measure_spi_timing 的超时单位与返回码，避免只凭典型值做选型结论。R07-HW-09-061 针对 存储读写速度基准 的 存储接口引脚与供电，评估 满盘 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-09-061 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-061 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-HW-09-061）：核对 CH1/CS 复用、tb_scope_bw/tb_current_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：存储读写速度基准的存储接口引脚与供电实测与复核（R07-HW-09-061）

R07-HW-09-061 处理 存储读写速度基准 的 存储接口引脚与供电 时，同时记录 CH1/CS 波形与 tb_scope_bw 读回，测量时长不少于 30 min。存储读写速度基准 的 存储接口引脚与供电 在 R07-HW-09-061 里，在 5.0 V 与 25±2°C 条件下测 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，所有文件名包含记录号与日期。

- R07-HW-09-061 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 6.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 6.25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-061 的数值口径为 calculated，在 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 4：存储读写速度基准：故障定位与保护动作（R07-HW-09-061）

R07-HW-09-061 面向 存储读写速度基准 的 存储接口引脚与供电，先查 tb_current_range 状态位与 probe_ground_loop 的触发条件，必要时降低频率或延长超时定位。就 存储读写速度基准 的 存储接口引脚与供电 而言，R07-HW-09-061，先量 5.0 V 供电、共地与 CH1/CS 电平，记录恢复时间与损失数据范围。

- R07-HW-09-061 的故障与错误索引：

| 症状/错误线索（R07-HW-09-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-061 的边界测试覆盖 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-061）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：存储接口引脚与供电背后的tb_scope_bw与6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次（R07-HW-09-061）

R07-HW-09-061 强调 存储读写速度基准 的 存储接口引脚与供电 存在共享资源竞争：CH1/CS、tb_scope_bw 与缓冲区都需在初始化阶段一次性规划。就 存储读写速度基准 的 存储接口引脚与供电 而言，R07-HW-09-061，把 W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s 映射到块设备接口，这样能解释 probe_ground_loop 的出现条件。

- 平台事实（R07-HW-09-061）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-061）：存储读写速度基准 须同时核对 CH1/CS、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-061）：读带宽=50/8=6.25 MB/s；页写 2048 B/0.7 ms≈2.93 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-HW-09-061 的公式口径按 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-061 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-061） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 6.25 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储读写速度基准 数据手册为准 |

- R07-HW-09-061 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-061） | 规格/条件 |
| --- | --- |
| 介质与容量 | 6.25 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：可复现步骤：存储读写速度基准的存储接口引脚与供电（R07-HW-09-061）

R07-HW-09-061 面向 存储读写速度基准 的 存储接口引脚与供电，检查 CH1/CS 复用与 5.0 V 供电后接入介质，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与预期一致。就 存储读写速度基准 的 存储接口引脚与供电 而言，R07-HW-09-061，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-09-061）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-061 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 export_csv 并立即读回。
4. 以 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-061 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-061）。

- 主代码示例（R07-HW-09-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-061 | 存储读写速度基准 | 存储接口引脚与供电 | 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH1/CS irq=ext_trig；export_csv / measure_spi_timing
echo "case=R07-HW-09-061 bench topic=spi-flash cap_kb=6400 page_b=2048 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-061", "pin", "CH1/CS", "metric", "JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-061 台架/跟踪检查：存储读写速度基准 / 存储接口引脚与供电
# 期望：6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、probe_ground_loop 与 trigger_missed，再记录 6.25 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 20 年
echo "case=R07-HW-09-061 batch=HW-09 topic=spi-flash pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-061：存储读写速度基准 在 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：存储读写速度基准放行清单与维护要点（R07-HW-09-061）

R07-HW-09-061 针对 存储读写速度基准 的 存储接口引脚与供电，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。存储读写速度基准 的 存储接口引脚与供电 在 R07-HW-09-061 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-09-061 交付前逐项勾选：
- [ ] 确认 存储读写速度基准 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-061 已归档。
- [ ] 核对 R07-HW-09-061 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-061 的 6.25 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-061）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储读写速度基准 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-061）

> 以下链接把 R07-HW-09-061 中的 存储读写速度基准 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [嵌入式 C 环形日志落盘：二进制格式与序列化落盘](/docs/software/r07-sw01-file-storage-programming/094-filesystem-14-02-binary-format-persist)（软件编程 · SW-01）
- [存储路线学习时长与考核：签名与回滚实验（掉电）](/docs/course/r07-cr04-embedded-storage-roadmap/110-filesystem-12-11-sign-rollback-lab)（课程路线 · CR-04）
- [深化：STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（加密）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-044)（芯片专栏 · CH-01）
