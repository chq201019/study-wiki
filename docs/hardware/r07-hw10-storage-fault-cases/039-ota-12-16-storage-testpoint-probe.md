---
category: hardware
description: 双 Bank 启动 BOOT 引脚冲突的存储测试点与仪器探头：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-056）。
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
title: 双 Bank 启动 BOOT 引脚冲突：存储测试点与仪器探头（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 双 Bank 启动 BOOT 引脚冲突：存储测试点与仪器探头（校验）

> 先看结论：双 Bank 启动 BOOT 引脚冲突 做 存储测试点与仪器探头 时，先量 CH3/MISO 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 tb_timebase/tb_scope_bw 确认配置已生效（R07-HW-10-056）。

R07-HW-10-056 索引：storage-testpoint-probe；存储测试点与仪器探头；校验；双 Bank 启动 BOOT 引脚冲突；tb_timebase；tb_scope_bw；capture_power_loss；measure_spi_timing；CH3/MISO；ext_trig；sample_rate_overflow；9f03db6e1d2b；校验 01173eb1392548d3b77b69c8；指纹 1d65589a0c24b54edf219cfd。 0x01173eb1392548d3b77b69c8 0x1d65589a0c24b54edf219cfd 0x9f03db6e1d2b 0x01173eb139259f03db。

## 知识点 1：双 Bank 启动 BOOT 引脚冲突的存储测试点与仪器探头：校验适用条件（R07-HW-10-056）

开始 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头 之前，R07-HW-10-056 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-HW-10-056 处理 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-10-056；对象：双 Bank 启动 BOOT 引脚冲突（HW-10 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-10-056）。

- R07-HW-10-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双 Bank 启动 BOOT 引脚冲突（HW-10）：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-056 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：存储测试点与仪器探头在双 Bank 启动 BOOT 引脚冲突上的表现（R07-HW-10-056）

R07-HW-10-056 针对 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，同时记录 CH3/MISO 波形与 tb_timebase 读回，所有文件名包含记录号与日期。按 R07-HW-10-056 的记录，双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-10-056 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-10-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | sample_rate_overflow | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-10-056 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 知识点 3：存储测试点与仪器探头背后的tb_timebase与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-10-056）

在 R07-HW-10-056 中，双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头 依赖 capture_power_loss 与 measure_spi_timing 的协作，任一返回错误都会让 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 偏离预期。按 R07-HW-10-056 的记录，双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，把 BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-10-056）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-056）：双 Bank 启动 BOOT 引脚冲突 须同时核对 CH3/MISO、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-10-056）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-10-056 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-056 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-056） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 双 Bank 启动 BOOT 引脚冲突 数据手册为准 |

- R07-HW-10-056 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-056） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：排错路径：存储测试点与仪器探头与tb_scope_bw（R07-HW-10-056）

对 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头 看门狗复位，R07-HW-10-056 保存复位源寄存器与心跳位图，定位未喂狗的任务。R07-HW-10-056 针对 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-10-056 的故障与错误索引：

| 症状/错误线索（R07-HW-10-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-056 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-056）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：对照与取舍：双 Bank 启动 BOOT 引脚冲突的存储测试点与仪器探头（R07-HW-10-056）

就 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头 而言，R07-HW-10-056，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-10-056 面向 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-10-056 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-056 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-056）：核对 CH3/MISO 复用、tb_timebase/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：双 Bank 启动 BOOT 引脚冲突的存储测试点与仪器探头（R07-HW-10-056）

面向后续维护，R07-HW-10-056 在文档中写明 tb_timebase 的敏感位、CH3/MISO 的复用冲突与 sample_rate_overflow 的恢复步骤。在 R07-HW-10-056 中，双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-10-056 交付前逐项勾选：
- [ ] 确认 双 Bank 启动 BOOT 引脚冲突 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-056 已归档。
- [ ] 核对 R07-HW-10-056 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-056 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-056）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 双 Bank 启动 BOOT 引脚冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：双 Bank 启动 BOOT 引脚冲突接线、配置与代码（R07-HW-10-056）

R07-HW-10-056 针对 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。对 双 Bank 启动 BOOT 引脚冲突 的 存储测试点与仪器探头，R07-HW-10-056，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-056）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-056 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-056 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-056）。

- 主代码示例（R07-HW-10-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-056 | 双 Bank 启动 BOOT 引脚冲突 | 存储测试点与仪器探头 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH3/MISO irq=ext_trig；capture_power_loss / measure_spi_timing
echo "case=R07-HW-10-056 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-056", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-056 台架/跟踪检查：双 Bank 启动 BOOT 引脚冲突 / 存储测试点与仪器探头
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-10-056 batch=HW-10 topic=ota pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-10-056：校验 验证中 双 Bank 启动 BOOT 引脚冲突 触发“sample_rate_overflow”；现场先量 3.3 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-HW-10-056）

> 以下链接把 R07-HW-10-056 中的 双 Bank 启动 BOOT 引脚冲突 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：磨损均衡动态与静态：写入放大与空间回收/GC（加密）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-035)（软件编程 · SW-03）
- [存储面试题 4 硬件与 EMC：产线烧录与测试实验（坏块）](/docs/course/r07-cr10-production-interview/056-sdcard-04-12-production-flash-lab)（课程路线 · CR-10）
- [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（量产）](/docs/chips/r07-ch06-riscv-domestic-storage/006-ota-09-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
