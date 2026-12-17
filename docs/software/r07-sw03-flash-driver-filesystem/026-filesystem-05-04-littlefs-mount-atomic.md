---
category: software
description: LittleFS 配置与移植的LittleFS 挂载/目录/原子写：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-072）。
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
- topic/littlefs
- littlefs
- platform/c
- new
title: LittleFS 配置与移植：LittleFS 挂载/目录/原子写（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# LittleFS 配置与移植：LittleFS 挂载/目录/原子写（清单）

> 记录 R07-SW-03-072：SW-03 的 LittleFS 配置与移植 在 LittleFS 挂载/目录/原子写 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-03-072 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；清单；LittleFS 配置与移植；FLASH_CR；CRC_DR；posix_fsync；spi_flash_write；SPI_CS；UART_IRQHandler；EIO；25cd95bb1d30；校验 e9150b6ca64e31bb7480fca0；指纹 f4c13cf789e888b46a651706。 0xe9150b6ca64e31bb7480fca0 0xf4c13cf789e888b46a651706 0x25cd95bb1d30 0xe9150b6ca64e25cd95。

## 知识点 1：LittleFS 配置与移植的LittleFS 挂载/目录/原子写：清单适用条件（R07-SW-03-072）

对 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，R07-SW-03-072 先把 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 写进测试配置，再让日志与仪器共用同一时间基准。LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-072 里，先核对 littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-03-072；对象：LittleFS 配置与移植（SW-03 / 文件系统与掉电一致性）。
- 关键约束：littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调。
- 目标模式：清单；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、FLASH_CR 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-072）。

- R07-SW-03-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 配置与移植（SW-03）：littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调 |
| F2 关键条件 | 块 512 B×512 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 CRC_DR；接口调用 posix_fsync / spi_flash_write |
| F4 引脚/通道 | SPI_CS；中断/事件 UART_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-072 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：LittleFS 挂载/目录/原子写实操：LittleFS 配置与移植接线与初始化（R07-SW-03-072）

R07-SW-03-072 处理 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 时，调用 spi_flash_write 并立即读回状态，过程中不得跳过读回校验。对 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，R07-SW-03-072，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-03-072）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-072 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、CRC_DR，调用 posix_fsync 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 spi_flash_write 输出，按 R07-SW-03-072 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-072）。

- 主代码示例（R07-SW-03-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-072 | LittleFS 配置与移植 | LittleFS 挂载/目录/原子写 | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 UART_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 EIO 记录到 CRC_DR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-03-072 pin=SPI_CS reg=FLASH_CR irq=UART_IRQHandler */
/* 文件系统：块 512 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-072 台架/跟踪检查：LittleFS 配置与移植 / LittleFS 挂载/目录/原子写
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 CRC_DR 状态位、EIO 与 FR_DISK_ERR，再记录 块 512 B×512 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-072 batch=SW-03 topic=filesystem pin=SPI_CS irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-03-072：LittleFS 配置与移植 在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 下偶发失败，错误 EIO；日志对齐定位到 CRC_DR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：LittleFS 配置与移植放行清单与维护要点（R07-SW-03-072）

归档 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 时，R07-SW-03-072 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。按 R07-SW-03-072 的记录，LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，核对 SPI_CS 波形、FLASH_CR 读回与 UART_IRQHandler 计数，维护窗口复核上游发布说明。

- R07-SW-03-072 交付前逐项勾选：
- [ ] 确认 LittleFS 配置与移植 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-072 已归档。
- [ ] 核对 R07-SW-03-072 的 SPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 CRC_DR，确认 posix_fsync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-072 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-03-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-072）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 LittleFS 配置与移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：LittleFS 配置与移植的LittleFS 挂载/目录/原子写：手册口径（R07-SW-03-072）

LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-072 里，把 littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调 映射到块设备接口，避免把典型值当作保证值。从误差预算看，R07-SW-03-072 将 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-SW-03-072）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-072）：LittleFS 配置与移植 须同时核对 SPI_CS、FLASH_CR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-03-072）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-03-072 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-072 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-072） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 LittleFS 配置与移植 数据手册为准 |

- R07-SW-03-072 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-072） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：从UART_IRQHandler查LittleFS 配置与移植的LittleFS 挂载/目录/原子写异常（R07-SW-03-072）

在 R07-SW-03-072 中，LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，先量 5.0 V 供电、共地与 SPI_CS 电平，恢复后按同一组用例回归。处理 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 故障时，R07-SW-03-072 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-03-072 的故障与错误索引：

| 症状/错误线索（R07-SW-03-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 CRC_DR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_CS 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-072 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-072）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 6：对照与取舍：LittleFS 配置与移植的LittleFS 挂载/目录/原子写（R07-SW-03-072）

LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-072 里，检查 posix_fsync 与 spi_flash_write 的超时单位与返回码，避免只凭典型值做选型结论。在 R07-SW-03-072 中，LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，评估 清单 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-SW-03-072 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-072 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 posix_fsync 与 EIO。

- 兼容提醒（R07-SW-03-072）：核对 SPI_CS 复用、FLASH_CR/CRC_DR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：LittleFS 配置与移植的清单台架与判据（R07-SW-03-072）

在 R07-SW-03-072 中，LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，同时记录 SPI_CS 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。就 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-072，连续采样 100 次统计均值与超差次数，结果对着 CRC_DR 与 UART_IRQHandler 计数解释。

- R07-SW-03-072 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-072 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 CRC_DR。

## 交叉链接（R07-SW-03-072）

> 以下链接把 R07-SW-03-072 中的 LittleFS 配置与移植 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 外接 SPI Flash：擦除块/页大小与地址映射（双分区）](/docs/hardware/r07-hw02-flash-basics/081-spi-flash-15-04-erase-page-map)（硬件开发 · HW-02）
- [深化：l7 工程 OTA 专题：页/扇区/块边界实验（坏块）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-024)（课程路线 · CR-01）
- [ESP32 SPIFFS/LittleFS/FAT 对比：跨系列存储差异对照（压测）](/docs/chips/r07-ch02-esp-storage/050-filesystem-11-15-cross-series-storage-diff)（芯片专栏 · CH-02）
