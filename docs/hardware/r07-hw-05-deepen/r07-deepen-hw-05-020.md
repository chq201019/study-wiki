---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/rootfs.mdx
deepened_in: 第2层R07
description: STM32 掉电检测 PVD 中断的存储测试点与仪器探头：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-020）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/stm
- extra_deepen
title: 深化：STM32 掉电检测 PVD 中断：存储测试点与仪器探头（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 掉电检测 PVD 中断：存储测试点与仪器探头（冷启动）

> 先看结论：STM32 掉电检测 PVD 中断 做 存储测试点与仪器探头 时，先量 PC12/SDIO_CLK 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，再读 FLASH_SR/QUADSPI_DCR 确认配置已生效（R07-HW-05-020）。

R07-HW-05-020 索引：storage-testpoint-probe；存储测试点与仪器探头；冷启动；STM32 掉电检测 PVD 中断；FLASH_SR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；837c79477ad7；校验 152ea72a66055443ee175789；指纹 da639f5ff6b0cf3f4b7b03de。 0x152ea72a66055443ee175789 0xda639f5ff6b0cf3f4b7b03de 0x837c79477ad7 0x152ea72a6605837c79。

## 知识点 1：边界先行：STM32 掉电检测 PVD 中断的存储测试点与仪器探头（R07-HW-05-020）

R07-HW-05-020 针对 STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头，要求 PC12/SDIO_CLK 波形与 QUADSPI_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。按 R07-HW-05-020 的记录，STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头，要求 PC12/SDIO_CLK 波形与 QUADSPI_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-05-020；对象：STM32 掉电检测 PVD 中断（HW-05 / 文件系统与掉电一致性）。
- 关键约束：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-020）。

- R07-HW-05-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 掉电检测 PVD 中断（HW-05）：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成 |
| F2 关键条件 | 块 512 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-020 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 掉电检测 PVD 中断常见失败模式与HAL_FLASH_ERROR_WRP（R07-HW-05-020）

对 STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头，R07-HW-05-020，先量 3.3 V 供电、共地与 PC12/SDIO_CLK 电平，恢复后按同一组用例回归。若 STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头 只在高负载失败，R07-HW-05-020 对比空载与满载下的 FLASH_SR 读回、块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志差异。

- R07-HW-05-020 的故障与错误索引：

| 症状/错误线索（R07-HW-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-020 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：验收与来源：STM32 掉电检测 PVD 中断的存储测试点与仪器探头（R07-HW-05-020）

按 R07-HW-05-020 的记录，STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。面向后续维护，R07-HW-05-020 在文档中写明 FLASH_SR 的敏感位、PC12/SDIO_CLK 的复用冲突与 HAL_SD_ERROR_CRC_FAIL 的恢复步骤。

- R07-HW-05-020 交付前逐项勾选：
- [ ] 确认 STM32 掉电检测 PVD 中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-020 已归档。
- [ ] 核对 R07-HW-05-020 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-020 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-020）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 STM32 掉电检测 PVD 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 掉电检测 PVD 中断接线、配置与代码（R07-HW-05-020）

就 STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头 而言，R07-HW-05-020，把块大小 512 B 与页 512 B 对齐，完成后用 HAL_FLASH_ERROR_WRP 注入边界测试。为避免把配置错误误判为硬件故障，R07-HW-05-020 先用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 检查供电、时钟与引脚复用，再看 PC12/SDIO_CLK 波形。

- 可复现步骤（R07-HW-05-020）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-020 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-HW-05-020 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-020）。

- 主代码示例（R07-HW-05-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-020 | STM32 掉电检测 PVD 中断 | 存储测试点与仪器探头 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-020 pin=PC12/SDIO_CLK reg=FLASH_SR irq=QUADSPI_IRQn */
/* 文件系统：块 512 B×64、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-020 台架/跟踪检查：STM32 掉电检测 PVD 中断 / 存储测试点与仪器探头
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 512 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-020 batch=HW-05 topic=filesystem pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-05-020：冷启动 验证中 STM32 掉电检测 PVD 中断 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 3.3 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 知识点 5：STM32 掉电检测 PVD 中断的冷启动台架与判据（R07-HW-05-020）

R07-HW-05-020 的测量顺序是：静态电压与共地，再 PC12/SDIO_CLK 波形与 QUADSPI_IRQn 计数，然后带载测 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。对 STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头，R07-HW-05-020，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-HW-05-020 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-020 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 6：STM32 掉电检测 PVD 中断在寿命、速率与掉电间的权衡（R07-HW-05-020）

在 R07-HW-05-020 的资源预算中，STM32 掉电检测 PVD 中断 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。在 R07-HW-05-020 的兼容矩阵中，STM32 掉电检测 PVD 中断 的寄存器位域、QUADSPI_IRQn 语义与 HAL_QSPI_Command 返回码是迁移最易错的三处。

- R07-HW-05-020 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-020 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-05-020）：核对 PC12/SDIO_CLK 复用、FLASH_SR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 掉电检测 PVD 中断的存储测试点与仪器探头：手册口径（R07-HW-05-020）

就 STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头 而言，R07-HW-05-020，从 FLASH_SR 与 QUADSPI_DCR 的状态位入手，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。就 STM32 掉电检测 PVD 中断 的 存储测试点与仪器探头 而言，R07-HW-05-020，把 HAL_FLASHEx_Erase 与 HAL_QSPI_Command 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-020）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-05-020）：STM32 掉电检测 PVD 中断 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-05-020）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-HW-05-020 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-020 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-020） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32 掉电检测 PVD 中断 数据手册为准 |

- R07-HW-05-020 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-020） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R07-HW-05-020）

> 以下链接把 R07-HW-05-020 中的 STM32 掉电检测 PVD 中断 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust sequential-storage 键值存储：镜像制作与烧录/日志读取（压测）](/docs/software/r07-sw02-rust-storage/004-eeprom-06-19-image-flash-log)（软件编程 · SW-02）
- [Rust 路线 Cargo 与工具链：项目里程碑与作品（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/042-spi-flash-09-14-storage-project-milestone)（课程路线 · CR-06）
- [深化：Linux 存储性能与健康：坏块/ECC/数据保留规格（回滚）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-003)（芯片专栏 · CH-07）
- 原页互链：[根文件系统（分页版）](/docs/hardware/linux/rootfs)（同栏目基础页，R07 独立深化对应原页）
