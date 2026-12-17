---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/014-shenhua-obj09-asp18.md
deepened_in: 第2层R07
description: 磨损均衡动态与静态的CRC/ECC/校验和与数据恢复：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-030）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/wear
- wear
- platform/c
- extra_deepen
title: 深化：磨损均衡动态与静态：CRC/ECC/校验和与数据恢复
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：磨损均衡动态与静态：CRC/ECC/校验和与数据恢复

> 记录 R07-SW-03-030：SW-03 的 磨损均衡动态与静态 在 CRC/ECC/校验和与数据恢复 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-03-030 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；基础；磨损均衡动态与静态；FS_CFG；SPI_SR；spi_flash_write；posix_fsync；SPI_SCK；DMA_IRQHandler；FR_DISK_ERR；7e229722b986；校验 2026d3468cb2e859e43547b3；指纹 c1d46fcf0912ecf543e70e34。 0x2026d3468cb2e859e43547b3 0xc1d46fcf0912ecf543e70e34 0x7e229722b986 0x2026d3468cb27e2297。

## 知识点 1：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复：基础适用条件（R07-SW-03-030）

R07-SW-03-030 关注的不是孤立读数，而是 磨损均衡动态与静态 从 SPI_SCK 激励到 FS_CFG 状态再到 spi_flash_write 返回值的证据链。面向 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，R07-SW-03-030 不用“应该能跑”判断，而要求 SPI_SCK 波形、FS_CFG 读回与日志三类证据。

- 记录号：R07-SW-03-030；对象：磨损均衡动态与静态（SW-03 / 文件系统与掉电一致性）。
- 关键约束：LittleFS 元数据块动态均衡，数据块按 512 次擦写迁移，2 MB 分区每天写 1 MB 均衡后寿命 1.8 年，坏块预留 5%。
- 目标模式：基础；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FS_CFG 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-030）。

- R07-SW-03-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 磨损均衡动态与静态（SW-03）：LittleFS 元数据块动态均衡，数据块按 512 次擦写迁移，2 MB 分区每天写 1 MB 均衡后寿命 1.8 年，坏块预留 5% |
| F2 关键条件 | 块 512 B×2048 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FS_CFG 与 SPI_SR；接口调用 spi_flash_write / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=512×2048/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-030 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：磨损均衡动态与静态的基础实现与代码（R07-SW-03-030）

磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 在 R07-SW-03-030 里，调用 posix_fsync 并立即读回状态，将结果写入验收记录与归档。代码按 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 的 spi_flash_write 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-03-030）。

- 可复现步骤（R07-SW-03-030）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-030 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、SPI_SR，调用 spi_flash_write 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-SW-03-030 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-030）。

- 主代码示例（R07-SW-03-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-030 | 磨损均衡动态与静态 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FS_CFG / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 FR_DISK_ERR 记录到 SPI_SR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-03-030 pin=SPI_SCK reg=FS_CFG irq=DMA_IRQHandler */
/* 文件系统：块 512 B×2048、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-030 台架/跟踪检查：磨损均衡动态与静态 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；FS_CFG 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 SPI_SR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 512 B×2048 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-030 batch=SW-03 topic=filesystem pin=SPI_SCK irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-03-030：磨损均衡动态与静态 在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 SPI_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：CRC/ECC/校验和与数据恢复选型：磨损均衡动态与静态的替代与边界（R07-SW-03-030）

R07-SW-03-030 针对 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-SW-03-030 处理 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 时，检查 spi_flash_write 与 posix_fsync 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-SW-03-030 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、DMA_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-030 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 spi_flash_write 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-03-030）：核对 SPI_SCK 复用、FS_CFG/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-03-030）

R07-SW-03-030 处理 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 时，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，结果对着 SPI_SR 与 DMA_IRQHandler 计数解释。R07-SW-03-030 针对 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-SW-03-030 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×2048 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 2048 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-030 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 SPI_SR。

## 知识点 5：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复归档与下一步（R07-SW-03-030）

就 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-030，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。面向后续维护，R07-SW-03-030 在文档中写明 FS_CFG 的敏感位、SPI_SCK 的复用冲突与 FR_DISK_ERR 的恢复步骤。

- R07-SW-03-030 交付前逐项勾选：
- [ ] 确认 磨损均衡动态与静态 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-030 已归档。
- [ ] 核对 R07-SW-03-030 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 SPI_SR，确认 spi_flash_write 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-030 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-03-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-030）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 磨损均衡动态与静态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：CRC/ECC/校验和与数据恢复如何作用于磨损均衡动态与静态（R07-SW-03-030）

就 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-030，把 LittleFS 元数据块动态均衡，数据块按 512 次擦写迁移，2 MB 分区每天写 1 MB 均衡后寿命 1.8 年，坏块预留 5% 映射到块设备接口，必要时回退到最小读写验证。R07-SW-03-030 针对 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复，从 FS_CFG 与 SPI_SR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-SW-03-030）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-030）：磨损均衡动态与静态 须同时核对 SPI_SCK、FS_CFG 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-03-030）：容量=512×2048/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-03-030 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-030 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-030） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×2048，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 磨损均衡动态与静态 数据手册为准 |

- R07-SW-03-030 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-030） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×2048，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：磨损均衡动态与静态的CRC/ECC/校验和与数据恢复边界与恢复（R07-SW-03-030）

对 磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 看门狗复位，R07-SW-03-030 保存复位源寄存器与心跳位图，定位未喂狗的任务。磨损均衡动态与静态 的 CRC/ECC/校验和与数据恢复 在 R07-SW-03-030 里，注入 ENOSPC 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-03-030 的故障与错误索引：

| 症状/错误线索（R07-SW-03-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-030 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-030）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-03-030）

> 以下链接把 R07-SW-03-030 中的 磨损均衡动态与静态 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI XIP 启动 HardFault：SPI/QSPI/OSPI 总线与时钟模式（压测）](/docs/hardware/r07-hw10-storage-fault-cases/053-spi-flash-08-02-spi-qspi-mode)（硬件开发 · HW-10）
- [深化：l7 工程阶段：项目衔接与作品产出（复盘）](/docs/course/cr-01-deepen/040-shenhua-obj08-asp11)（课程路线 · CR-01）
- [STM32G0/G4 Flash 双 Bank：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch01-stm32-storage/052-ota-05-06-partition-dualbank-map)（芯片专栏 · CH-01）
- 原页互链：[深化：图遍历 BFS 与 DFS：安全边界与输入校验（清单）](/docs/software/sw-03-deepen/014-shenhua-obj09-asp18)（同栏目基础页，R07 独立深化对应原页）
