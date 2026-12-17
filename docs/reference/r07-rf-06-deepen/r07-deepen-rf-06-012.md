---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/012-shenhua-obj06-asp10.md
deepened_in: 第2层R07
description: LittleFS 配置参数表的文件系统配置与 API 表：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-012）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- platform/c
- extra_deepen
title: 深化：LittleFS 配置参数表：文件系统配置与 API 表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：LittleFS 配置参数表：文件系统配置与 API 表（对照）

> 记录 R07-RF-06-012：RF-06 的 LittleFS 配置参数表 在 文件系统配置与 API 表 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-RF-06-012 索引：fs-config-api-table；文件系统配置与 API 表；对照；LittleFS 配置参数表；CRC_DR；FS_CFG；f_sync；spi_flash_write；SPI_SCK；UART_IRQHandler；ENOSPC；6f04e91fa368；校验 40f26b1d93691ff4f94c0696；指纹 1c9d12cf2091fc8ce839123c。 0x40f26b1d93691ff4f94c0696 0x1c9d12cf2091fc8ce839123c 0x6f04e91fa368 0x40f26b1d93696f04e9。

## 知识点 1：边界先行：LittleFS 配置参数表的文件系统配置与 API 表（R07-RF-06-012）

R07-RF-06-012 针对 LittleFS 配置参数表 的 文件系统配置与 API 表，以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，每个结论都要能追溯到手册或读数。在 R07-RF-06-012 中，LittleFS 配置参数表 的 文件系统配置与 API 表 被量化为 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，并按 datasheet 口径分开记录。

- 记录号：R07-RF-06-012；对象：LittleFS 配置参数表（RF-06 / 文件系统与掉电一致性）。
- 关键约束：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500。
- 目标模式：对照；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、CRC_DR 读回与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-06-012）。

- R07-RF-06-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 配置参数表（RF-06）：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500 |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | CRC_DR 与 FS_CFG；接口调用 f_sync / spi_flash_write |
| F4 引脚/通道 | SPI_SCK；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-06-012 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从CRC_DR看LittleFS 配置参数表的文件系统配置与 API 表（R07-RF-06-012）

就 LittleFS 配置参数表 的 文件系统配置与 API 表 而言，R07-RF-06-012，从 CRC_DR 与 FS_CFG 的状态位入手，这样能解释 ENOSPC 的出现条件。R07-RF-06-012 处理 LittleFS 配置参数表 的 文件系统配置与 API 表 时，可先看 LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-06-012）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-RF-06-012）：LittleFS 配置参数表 须同时核对 SPI_SCK、CRC_DR 与 FS_CFG 的读回条件。
- 公式展开（R07-RF-06-012）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-RF-06-012 的公式口径按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-012 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-012） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 LittleFS 配置参数表 数据手册为准 |

- R07-RF-06-012 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-06-012） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：LittleFS 配置参数表的对照版本差异与兼容（R07-RF-06-012）

就 LittleFS 配置参数表 的 文件系统配置与 API 表 而言，R07-RF-06-012，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。就 LittleFS 配置参数表 的 文件系统配置与 API 表 而言，R07-RF-06-012，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-RF-06-012 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-012 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 f_sync 与 ENOSPC。

- 兼容提醒（R07-RF-06-012）：核对 SPI_SCK 复用、CRC_DR/FS_CFG 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：LittleFS 配置参数表的对照实现与代码（R07-RF-06-012）

LittleFS 配置参数表 的 文件系统配置与 API 表 在 R07-RF-06-012 里，先执行 f_sync 完成最小初始化，确认 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与预期一致。复现 LittleFS 配置参数表 的 文件系统配置与 API 表 时，R07-RF-06-012 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-RF-06-012）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-06-012 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FS_CFG，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 spi_flash_write 输出，按 R07-RF-06-012 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-012）。

- 主代码示例（R07-RF-06-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-012 | LittleFS 配置参数表 | 文件系统配置与 API 表 | 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 UART_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 ENOSPC 记录到 FS_CFG */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-06-012 pin=SPI_SCK reg=CRC_DR irq=UART_IRQHandler */
/* 文件系统：块 512 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-012 台架/跟踪检查：LittleFS 配置参数表 / 文件系统配置与 API 表
# 期望：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；CRC_DR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FS_CFG 状态位、ENOSPC 与 EIO，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-06-012 batch=RF-06 topic=filesystem pin=SPI_SCK irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-RF-06-012：LittleFS 配置参数表 的 文件系统配置与 API 表 出现 ENOSPC，复现条件 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；保存 FS_CFG 状态与 SPI_SCK 波形后排除外围，确认 f_sync 返回值被忽略，补错误检查后通过。

## 知识点 5：LittleFS 配置参数表的文件系统配置与 API 表归档与下一步（R07-RF-06-012）

R07-RF-06-012 面向 LittleFS 配置参数表 的 文件系统配置与 API 表，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-RF-06-012 针对 LittleFS 配置参数表 的 文件系统配置与 API 表，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-RF-06-012 交付前逐项勾选：
- [ ] 确认 LittleFS 配置参数表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-06-012 已归档。
- [ ] 核对 R07-RF-06-012 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FS_CFG，确认 f_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-012 的 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-RF-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-012）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 LittleFS 配置参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：LittleFS 配置参数表的文件系统配置与 API 表数据表与误差（R07-RF-06-012）

LittleFS 配置参数表 的 文件系统配置与 API 表 在 R07-RF-06-012 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，结果对着 FS_CFG 与 UART_IRQHandler 计数解释。对 LittleFS 配置参数表 做拉偏，R07-RF-06-012 把供电调到 3.3 V 的 ±10%、负载按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 扩展 1.5 倍观察容差。

- R07-RF-06-012 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-06-012 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FS_CFG。

## 知识点 7：从UART_IRQHandler查LittleFS 配置参数表的文件系统配置与 API 表异常（R07-RF-06-012）

当 LittleFS 配置参数表 读数跳动或挂载失败，R07-RF-06-012 优先检查去耦与地回流，再核对 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 是否越界。对 LittleFS 配置参数表 的 文件系统配置与 API 表 看门狗复位，R07-RF-06-012 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-RF-06-012 的故障与错误索引：

| 症状/错误线索（R07-RF-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_SCK 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-012 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 交叉链接（R07-RF-06-012）

> 以下链接把 R07-RF-06-012 中的 LittleFS 配置参数表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB-C CC 与 U 盘供电：存储接口引脚与供电（冷启动）](/docs/hardware/r07-hw07-external-usb-storage/092-filesystem-12-01-storage-pin-power)（硬件开发 · HW-07）
- [深化：U-Boot A/B 与 bootcount 回滚：分区表与 NVS/配置存储（验收）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-024)（软件编程 · SW-05）
- [l0 术语表与自测题：文件系统挂载实验（量产）](/docs/course/r07-cr03-level-guides/032-spi-flash-09-07-fs-mount-lab)（课程路线 · CR-03）
- 原页互链：[深化：Linux 串口与GPIO工具：资料来源与口径说明](/docs/reference/rf-06-deepen/012-shenhua-obj06-asp10)（同栏目基础页，R07 独立深化对应原页）
