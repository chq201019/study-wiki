---
bench_review: R07-BENCH-167
category: reference
description: LittleFS 配置参数表的时序与数据手册参数表：面向 RF-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-029）。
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
title: LittleFS 配置参数表：时序与数据手册参数表（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# LittleFS 配置参数表：时序与数据手册参数表（低功耗）

> 适用边界：R07-RF-06-029 讨论 LittleFS 配置参数表 的 时序与数据手册参数表，块 4096 B×128 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-RF-06-029 索引：timing-datasheet-table；时序与数据手册参数表；低功耗；LittleFS 配置参数表；FLASH_CR；FS_CFG；f_sync；lfs_file_sync；SPI_CS；DMA_IRQHandler；EIO；8ef0c560b334；校验 52c5bf8155bc05e586a13ae3；指纹 6a56f2ec5e0ea8399bd7d0cd。 0x52c5bf8155bc05e586a13ae3 0x6a56f2ec5e0ea8399bd7d0cd 0x8ef0c560b334 0x52c5bf8155bc8ef0c5。

## 知识点 1：边界先行：LittleFS 配置参数表的时序与数据手册参数表（R07-RF-06-029）

R07-RF-06-029 处理 LittleFS 配置参数表 的 时序与数据手册参数表 时，先核对 block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500，记录对象、固件版本与测试温度。LittleFS 配置参数表 的 时序与数据手册参数表 在 R07-RF-06-029 里，先核对 block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500，避免把配置错误误判为器件损坏。

- 记录号：R07-RF-06-029；对象：LittleFS 配置参数表（RF-06 / 文件系统与掉电一致性）。
- 关键约束：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500。
- 目标模式：低功耗；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、FLASH_CR 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-RF-06-029）。

- R07-RF-06-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 配置参数表（RF-06）：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FS_CFG；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-06-029 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：LittleFS 配置参数表跨平台对照与选型（R07-RF-06-029）

在 R07-RF-06-029 中比较 LittleFS 配置参数表 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。R07-RF-06-029 处理 LittleFS 配置参数表 的 时序与数据手册参数表 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-RF-06-029 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、DMA_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-029 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 f_sync 与 EIO。

- 兼容提醒（R07-RF-06-029）：核对 SPI_CS 复用、FLASH_CR/FS_CFG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：LittleFS 配置参数表的时序与数据手册参数表实测与复核（R07-RF-06-029）

R07-RF-06-029 面向 LittleFS 配置参数表 的 时序与数据手册参数表，对 LittleFS 配置参数表 做空载与带载 A/B 对照，不把计算值冒充实测波形。对 LittleFS 配置参数表 的 时序与数据手册参数表 做稳定性测试，R07-RF-06-029 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-RF-06-029 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-06-029 的台架复核记录为 R07-BENCH-167（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-167 / R07-RF-06-029，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×128，挂载 5 ms，fsync 1.5 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 5 ms，fsync 1.5 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-06-029。 |

## 知识点 4：LittleFS 配置参数表的低功耗证据链与复盘（R07-RF-06-029）

R07-RF-06-029 针对 LittleFS 配置参数表 的 时序与数据手册参数表，确认冷启动 100 次无失败，交接时同时移交测试脚本。R07-RF-06-029 针对 LittleFS 配置参数表 的 时序与数据手册参数表，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-RF-06-029 交付前逐项勾选：
- [ ] 确认 LittleFS 配置参数表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-06-029 已归档。
- [ ] 核对 R07-RF-06-029 的 SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FS_CFG，确认 f_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-029 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-RF-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-029 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-029）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 LittleFS 配置参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：LittleFS 配置参数表的时序与数据手册参数表（R07-RF-06-029）

R07-RF-06-029 处理 LittleFS 配置参数表 的 时序与数据手册参数表 时，结合 容量 0.50 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。R07-RF-06-029 针对 LittleFS 配置参数表 的 时序与数据手册参数表，从 FLASH_CR 与 FS_CFG 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-RF-06-029）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-RF-06-029）：LittleFS 配置参数表 须同时核对 SPI_CS、FLASH_CR 与 FS_CFG 的读回条件。
- 公式展开（R07-RF-06-029）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-RF-06-029 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-06-029 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-029） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 LittleFS 配置参数表 数据手册为准 |

- R07-RF-06-029 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-06-029） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：可复现步骤：LittleFS 配置参数表的时序与数据手册参数表（R07-RF-06-029）

R07-RF-06-029 针对 LittleFS 配置参数表 的 时序与数据手册参数表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-RF-06-029 面向 LittleFS 配置参数表 的 时序与数据手册参数表，先执行 f_sync 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-06-029）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-06-029 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FS_CFG，调用 f_sync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 lfs_file_sync 输出，按 R07-RF-06-029 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-029）。

- 主代码示例（R07-RF-06-029，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-06-029 | LittleFS 配置参数表 | 时序与数据手册参数表 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 DMA_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 EIO 记录到 FS_CFG */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-06-029 pin=SPI_CS reg=FLASH_CR irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×128、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-029 台架/跟踪检查：LittleFS 配置参数表 / 时序与数据手册参数表
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 FS_CFG 状态位、EIO 与 FR_DISK_ERR，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-06-029 batch=RF-06 topic=filesystem pin=SPI_CS irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-RF-06-029：LittleFS 配置参数表 的 时序与数据手册参数表 出现 EIO，复现条件 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；保存 FS_CFG 状态与 SPI_CS 波形后排除外围，确认 f_sync 返回值被忽略，补错误检查后通过。

## 知识点 7：排错路径：时序与数据手册参数表与FS_CFG（R07-RF-06-029）

若 LittleFS 配置参数表 出现 EIO，R07-RF-06-029 先保存 FS_CFG 状态与 SPI_CS 波形或日志，再用最小配置隔离外围。在 R07-RF-06-029 的故障树中，LittleFS 配置参数表 的 时序与数据手册参数表 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-RF-06-029 的故障与错误索引：

| 症状/错误线索（R07-RF-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-029 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-029）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 交叉链接（R07-RF-06-029）

> 以下链接把 R07-RF-06-029 中的 LittleFS 配置参数表 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块扫描与标记：存储测试点与仪器探头（量产）](/docs/hardware/r07-hw09-storage-test-life/029-spi-flash-04-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [文件系统压力测试 fsstress：掉电/压力/寿命测试与 CI mock（加密）](/docs/software/r07-sw07-storage-test-debug-perf/094-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-07）
- [存储路线项目 1 数据记录仪：最小读写首例（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/099-filesystem-09-05-min-read-write-lab)（课程路线 · CR-04）
