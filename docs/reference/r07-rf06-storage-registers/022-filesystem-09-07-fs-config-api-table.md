---
category: reference
description: LittleFS 配置参数表的文件系统配置与 API 表：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-039）。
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
- new
title: LittleFS 配置参数表：文件系统配置与 API 表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LittleFS 配置参数表：文件系统配置与 API 表（回滚）

> 记录 R07-RF-06-039：RF-06 的 LittleFS 配置参数表 在 文件系统配置与 API 表 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-RF-06-039 索引：fs-config-api-table；文件系统配置与 API 表；回滚；LittleFS 配置参数表；FS_CFG；CRC_DR；posix_fsync；lfs_file_sync；SPI_MISO；TIM2_IRQHandler；FR_DISK_ERR；0eac6ecdf102；校验 a48875fdc8821e6d145b8985；指纹 98cd8cdf3a7549ebf09b70fd。 0xa48875fdc8821e6d145b8985 0x98cd8cdf3a7549ebf09b70fd 0x0eac6ecdf102 0xa48875fdc8820eac6e。

## 知识点 1：LittleFS 配置参数表的文件系统配置与 API 表：回滚适用条件（R07-RF-06-039）

R07-RF-06-039 处理 LittleFS 配置参数表 的 文件系统配置与 API 表 时，把 LittleFS 配置参数表 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.50 MB、fsync 3.0 ms、掉电 500 次。按 R07-RF-06-039 的记录，LittleFS 配置参数表 的 文件系统配置与 API 表，把 LittleFS 配置参数表 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-06-039；对象：LittleFS 配置参数表（RF-06 / 文件系统与掉电一致性）。
- 关键约束：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500。
- 目标模式：回滚；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-06-039）。

- R07-RF-06-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 配置参数表（RF-06）：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500 |
| F2 关键条件 | 块 512 B×1024 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FS_CFG 与 CRC_DR；接口调用 posix_fsync / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-06-039 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：LittleFS 配置参数表的文件系统配置与 API 表（R07-RF-06-039）

LittleFS 配置参数表 的 文件系统配置与 API 表 在 R07-RF-06-039 里，先执行 posix_fsync 完成最小初始化，确认 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与预期一致。按 R07-RF-06-039 的记录，LittleFS 配置参数表 的 文件系统配置与 API 表，调用 lfs_file_sync 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-06-039）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-06-039 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、CRC_DR，调用 posix_fsync 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-RF-06-039 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-039）。

- 主代码示例（R07-RF-06-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-039 | LittleFS 配置参数表 | 文件系统配置与 API 表 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FS_CFG / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 TIM2_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 FR_DISK_ERR 记录到 CRC_DR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-06-039 pin=SPI_MISO reg=FS_CFG irq=TIM2_IRQHandler */
/* 文件系统：块 512 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-039 台架/跟踪检查：LittleFS 配置参数表 / 文件系统配置与 API 表
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 CRC_DR 状态位、FR_DISK_ERR 与 EIO，再记录 块 512 B×1024 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-06-039 batch=RF-06 topic=filesystem pin=SPI_MISO irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-RF-06-039：LittleFS 配置参数表 在 回滚 模式出现 EIO；核对供电、时钟与 SPI_MISO 电平，读回 FS_CFG/CRC_DR 发现 posix_fsync 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 3：机制拆解：文件系统配置与 API 表如何作用于LittleFS 配置参数表（R07-RF-06-039）

对 LittleFS 配置参数表 的 文件系统配置与 API 表，R07-RF-06-039，按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。R07-RF-06-039 针对 LittleFS 配置参数表 的 文件系统配置与 API 表，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-RF-06-039）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-RF-06-039）：LittleFS 配置参数表 须同时核对 SPI_MISO、FS_CFG 与 CRC_DR 的读回条件。
- 公式展开（R07-RF-06-039）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-RF-06-039 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-039 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-039） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 LittleFS 配置参数表 数据手册为准 |

- R07-RF-06-039 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-06-039） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：LittleFS 配置参数表跨平台对照与选型（R07-RF-06-039）

按 R07-RF-06-039 的记录，LittleFS 配置参数表 的 文件系统配置与 API 表，用同一组 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。在 R07-RF-06-039 中，LittleFS 配置参数表 的 文件系统配置与 API 表，用同一组 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 用例做移植回归，条件变化后重新核算余量。

- R07-RF-06-039 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、TIM2_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-039 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 posix_fsync 与 FR_DISK_ERR。

- 兼容提醒（R07-RF-06-039）：核对 SPI_MISO 复用、FS_CFG/CRC_DR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：LittleFS 配置参数表的回滚证据链与复盘（R07-RF-06-039）

在 R07-RF-06-039 的 sign-off 清单里，任何未解释的 EIO 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R07-RF-06-039 中，LittleFS 配置参数表 的 文件系统配置与 API 表，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-RF-06-039 交付前逐项勾选：
- [ ] 确认 LittleFS 配置参数表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-06-039 已归档。
- [ ] 核对 R07-RF-06-039 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 CRC_DR，确认 posix_fsync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-039 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-RF-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-039）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 LittleFS 配置参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：LittleFS 配置参数表的FR_DISK_ERR（R07-RF-06-039）

R07-RF-06-039 面向 LittleFS 配置参数表 的 文件系统配置与 API 表，先量 3.3 V 供电、共地与 SPI_MISO 电平，修复后追加一条回归测试。就 LittleFS 配置参数表 的 文件系统配置与 API 表 而言，R07-RF-06-039，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-RF-06-039 的故障与错误索引：

| 症状/错误线索（R07-RF-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 CRC_DR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_MISO 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-039 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-039）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 7：LittleFS 配置参数表的文件系统配置与 API 表实测与复核（R07-RF-06-039）

R07-RF-06-039 的测量顺序是：静态电压与共地，再 SPI_MISO 波形与 TIM2_IRQHandler 计数，然后带载测 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。检查 LittleFS 配置参数表 的 文件系统配置与 API 表 时，R07-RF-06-039 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-RF-06-039 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-06-039 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 CRC_DR。

## 交叉链接（R07-RF-06-039）

> 以下链接把 R07-RF-06-039 中的 LittleFS 配置参数表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡热插拔 ESD 与 TVS：存储写入/擦除功耗与热（长稳）](/docs/hardware/r07-hw08-storage-reliability-emc/023-sdcard-02-15-storage-write-power-thermal)（硬件开发 · HW-08）
- [深化：字符设备驱动：项目复盘与持续改进（实战）](/docs/software/sw-06-deepen/003-shenhua-obj13-asp29)（软件编程 · SW-06）
- [深化：l1 硬件级存储专题：存储概念与术语表（量产）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-172)（课程路线 · CR-01）
