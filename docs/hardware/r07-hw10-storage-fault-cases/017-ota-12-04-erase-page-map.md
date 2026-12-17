---
category: hardware
description: 双 Bank 启动 BOOT 引脚冲突的擦除块/页大小与地址映射：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-034）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/bench
- new
title: 双 Bank 启动 BOOT 引脚冲突：擦除块/页大小与地址映射（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 双 Bank 启动 BOOT 引脚冲突：擦除块/页大小与地址映射（对照）

> 阅读提示：R07-HW-10-034 属于 硬件开发 · HW-10「存储与 OTA 故障排查案例：Flash ID 读不出、JEDEC ID 错、SD 卡不识别、文件系统损坏、OTA 失败重启、eMMC 不稳定」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-HW-10-034 索引：erase-page-map；擦除块/页大小与地址映射；对照；双 Bank 启动 BOOT 引脚冲突；tb_timebase；tb_current_range；decode_spi；measure_spi_timing；CH3/MISO；ext_trig；probe_ground_loop；db27caaa4ebb；校验 7eabb4eff959e188c6b1fca2；指纹 39402fa25c63b9e33dc9979f。 0x7eabb4eff959e188c6b1fca2 0x39402fa25c63b9e33dc9979f 0xdb27caaa4ebb 0x7eabb4eff959db27ca。

## 知识点 1：擦除块/页大小与地址映射落点：双 Bank 启动 BOOT 引脚冲突判定口径（R07-HW-10-034）

R07-HW-10-034 处理 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射 时，先核对 BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离，记录对象、固件版本与测试温度。R07-HW-10-034 面向 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射，以 5.0 V 供电与 tb_current_range 状态为起判条件，与 probe_ground_loop 的恢复路径一并检查。

- 记录号：R07-HW-10-034；对象：双 Bank 启动 BOOT 引脚冲突（HW-10 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离。
- 目标模式：对照；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-10-034）。

- R07-HW-10-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双 Bank 启动 BOOT 引脚冲突（HW-10）：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-034 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：双 Bank 启动 BOOT 引脚冲突的擦除块/页大小与地址映射：手册口径（R07-HW-10-034）

R07-HW-10-034 用公式把 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射 落到数值：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。若把 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射 写成初始化序列，R07-HW-10-034 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-10-034）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-034）：双 Bank 启动 BOOT 引脚冲突 须同时核对 CH3/MISO、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-034）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-10-034 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-034 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-034） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 双 Bank 启动 BOOT 引脚冲突 数据手册为准 |

- R07-HW-10-034 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-034） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：双 Bank 启动 BOOT 引脚冲突验收清单与归档（R07-HW-10-034）

R07-HW-10-034 面向 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。对 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射，R07-HW-10-034，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-10-034 交付前逐项勾选：
- [ ] 确认 双 Bank 启动 BOOT 引脚冲突 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-034 已归档。
- [ ] 核对 R07-HW-10-034 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 decode_spi 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-034 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-034）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 双 Bank 启动 BOOT 引脚冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：双 Bank 启动 BOOT 引脚冲突与相邻存储方案对照（R07-HW-10-034）

R07-HW-10-034 处理 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射 时，评估 对照 场景下的供电与掉电裕量，记录替代料批次与供货周期。若把 双 Bank 启动 BOOT 引脚冲突 迁移到其他平台，R07-HW-10-034 要求复用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 CH3/MISO 时序与 probe_ground_loop 处理差异。

- R07-HW-10-034 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-034 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 decode_spi 与 probe_ground_loop。

- 兼容提醒（R07-HW-10-034）：核对 CH3/MISO 复用、tb_timebase/tb_current_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：双 Bank 启动 BOOT 引脚冲突的对照实现与代码（R07-HW-10-034）

就 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射 而言，R07-HW-10-034，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。就 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射 而言，R07-HW-10-034，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-034）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-034 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 decode_spi 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-034 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-034）。

- 主代码示例（R07-HW-10-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-034 | 双 Bank 启动 BOOT 引脚冲突 | 擦除块/页大小与地址映射 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH3/MISO irq=ext_trig；decode_spi / measure_spi_timing
echo "case=R07-HW-10-034 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-034", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-034 台架/跟踪检查：双 Bank 启动 BOOT 引脚冲突 / 擦除块/页大小与地址映射
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、probe_ground_loop 与 trigger_missed，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-10-034 batch=HW-10 topic=ota pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-10-034：对照 验证中 双 Bank 启动 BOOT 引脚冲突 触发“probe_ground_loop”；现场先量 5.0 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：双 Bank 启动 BOOT 引脚冲突常见失败模式与trigger_missed（R07-HW-10-034）

对 双 Bank 启动 BOOT 引脚冲突 的偶发失败，R07-HW-10-034 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。就 双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射 而言，R07-HW-10-034，对比正常与失败现场的 tb_timebase 读回，记录恢复时间与损失数据范围。

- R07-HW-10-034 的故障与错误索引：

| 症状/错误线索（R07-HW-10-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-034 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-034）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的双 Bank 启动 BOOT 引脚冲突（R07-HW-10-034）

在 R07-HW-10-034 中，双 Bank 启动 BOOT 引脚冲突 的 擦除块/页大小与地址映射，同时记录 CH3/MISO 波形与 tb_timebase 读回，确保第二个人能按记录复现。对 双 Bank 启动 BOOT 引脚冲突 做拉偏，R07-HW-10-034 把供电调到 5.0 V 的 ±10%、负载按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。

- R07-HW-10-034 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-10-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | probe_ground_loop | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-10-034 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 交叉链接（R07-HW-10-034）

> 以下链接把 R07-HW-10-034 中的 双 Bank 启动 BOOT 引脚冲突 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [二进制结构体序列化落盘：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw01-file-storage-programming/189-filesystem-05-10-crc-ecc-recovery)（软件编程 · SW-01）
- [存储面试题 4 硬件与 EMC：接线与电平检查（高速）](/docs/course/r07-cr10-production-interview/015-sdcard-04-04-wiring-level-check)（课程路线 · CR-10）
- [RP2040 MicroPython 存储：SDIO/SDMMC 与 SD 卡（回滚）](/docs/chips/r07-ch03-rp2040-rp2350-storage/020-filesystem-05-04-sdio-sdmmc-map)（芯片专栏 · CH-03）
