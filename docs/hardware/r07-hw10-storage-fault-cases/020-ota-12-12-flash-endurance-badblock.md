---
category: hardware
description: 双 Bank 启动 BOOT 引脚冲突的Flash 寿命/坏块与数据保留：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-037）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/bench
- new
title: 双 Bank 启动 BOOT 引脚冲突：Flash 寿命/坏块与数据保留（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 双 Bank 启动 BOOT 引脚冲突：Flash 寿命/坏块与数据保留（回滚）

> 记录 R07-HW-10-037：HW-10 的 双 Bank 启动 BOOT 引脚冲突 在 Flash 寿命/坏块与数据保留 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-HW-10-037 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；回滚；双 Bank 启动 BOOT 引脚冲突；tb_current_range；tb_timebase；decode_spi；measure_spi_timing；CH2/SCK；ext_trig；trigger_missed；89d1ded17cfc；校验 fd0a4e01743f7d1e32bc9120；指纹 26e5fa30e509152d7019e391。 0xfd0a4e01743f7d1e32bc9120 0x26e5fa30e509152d7019e391 0x89d1ded17cfc 0xfd0a4e01743f89d1de。

## 知识点 1：双 Bank 启动 BOOT 引脚冲突 · Flash 寿命/坏块与数据保留：回滚结论与边界（R07-HW-10-037）

R07-HW-10-037 针对 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。R07-HW-10-037 针对 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留，要求 CH2/SCK 波形与 ext_trig 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-10-037；对象：双 Bank 启动 BOOT 引脚冲突（HW-10 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离。
- 目标模式：回滚；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-10-037）。

- R07-HW-10-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双 Bank 启动 BOOT 引脚冲突（HW-10）：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-037 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：双 Bank 启动 BOOT 引脚冲突的回滚证据链与复盘（R07-HW-10-037）

如果 双 Bank 启动 BOOT 引脚冲突 涉及低功耗或故障安全，R07-HW-10-037 放行前额外确认唤醒源、看门狗超时与调试口锁定。最后检查 双 Bank 启动 BOOT 引脚冲突 的跨栏目链接与资料来源，R07-HW-10-037 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-HW-10-037 交付前逐项勾选：
- [ ] 确认 双 Bank 启动 BOOT 引脚冲突 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-037 已归档。
- [ ] 核对 R07-HW-10-037 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-037 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-10-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-037）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 双 Bank 启动 BOOT 引脚冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：双 Bank 启动 BOOT 引脚冲突的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-10-037）

按 R07-HW-10-037 的记录，双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。在 R07-HW-10-037 中，双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留，同时记录 CH2/SCK 波形与 tb_current_range 读回，确保第二个人能按记录复现。

- R07-HW-10-037 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-10-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | trigger_missed | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-10-037 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 4：双 Bank 启动 BOOT 引脚冲突的回滚实现与代码（R07-HW-10-037）

在 R07-HW-10-037 的复现实验中，先断开负载只留 CH2/SCK 与参考地，确认 tb_current_range 复位值后再接入存储介质。R07-HW-10-037 面向 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留，先执行 decode_spi 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-037）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-037 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 decode_spi 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-037 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-037）。

- 主代码示例（R07-HW-10-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-037 | 双 Bank 启动 BOOT 引脚冲突 | Flash 寿命/坏块与数据保留 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH2/SCK irq=ext_trig；decode_spi / measure_spi_timing
echo "case=R07-HW-10-037 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-037", "pin", "CH2/SCK", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-037 台架/跟踪检查：双 Bank 启动 BOOT 引脚冲突 / Flash 寿命/坏块与数据保留
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-10-037 batch=HW-10 topic=ota pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-10-037：回滚 验证中 双 Bank 启动 BOOT 引脚冲突 触发“trigger_missed”；现场先量 1.8 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_current_range 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：双 Bank 启动 BOOT 引脚冲突在寿命、速率与掉电间的权衡（R07-HW-10-037）

就 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留 而言，R07-HW-10-037，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。在 R07-HW-10-037 的 回滚 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-HW-10-037 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-037 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R07-HW-10-037）：核对 CH2/SCK 复用、tb_current_range/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：从ext_trig查双 Bank 启动 BOOT 引脚冲突的Flash 寿命/坏块与数据保留异常（R07-HW-10-037）

R07-HW-10-037 针对 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留，先量 1.8 V 供电、共地与 CH2/SCK 电平，将结论补进本页故障树。R07-HW-10-037 面向 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-10-037 的故障与错误索引：

| 症状/错误线索（R07-HW-10-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-037 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-037）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：Flash 寿命/坏块与数据保留背后的tb_current_range与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-10-037）

R07-HW-10-037 用公式把 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留 落到数值：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。理解 双 Bank 启动 BOOT 引脚冲突 的 Flash 寿命/坏块与数据保留 可先画时序（R07-HW-10-037）：decode_spi 触发→CH2/SCK 变化→ext_trig 置位→measure_spi_timing 处理并回读 tb_current_range。

- 平台事实（R07-HW-10-037）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-037）：双 Bank 启动 BOOT 引脚冲突 须同时核对 CH2/SCK、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-10-037）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-10-037 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-037 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-037） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 双 Bank 启动 BOOT 引脚冲突 数据手册为准 |

- R07-HW-10-037 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-037） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R07-HW-10-037）

> 以下链接把 R07-HW-10-037 中的 双 Bank 启动 BOOT 引脚冲突 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTPS OTA 与断点续传：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw05-ota-firmware-update/115-ota-02-10-crc-ecc-recovery)（软件编程 · SW-05）
- [能力地图与自评分级：原子写与掉电实验（量产）](/docs/course/r07-cr10-production-interview/049-filesystem-05-08-atomic-powerloss-lab)（课程路线 · CR-10）
- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（长稳）](/docs/chips/r07-ch04-nrf-storage/015-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
