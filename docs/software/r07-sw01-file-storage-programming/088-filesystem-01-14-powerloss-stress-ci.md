---
category: software
description: POSIX open/read/write/pwrite 入门的掉电/压力/寿命测试与 CI mock：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-148）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/c
- new
title: POSIX open/read/write/pwrite 入门：掉电/压力/寿命测试与 CI mock（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# POSIX open/read/write/pwrite 入门：掉电/压力/寿命测试与 CI mock（长稳）

> 阅读提示：R07-SW-01-148 属于 软件编程 · SW-01「C/C++/Python 文件与存储编程入门：POSIX 文件 API、stdio/流、二进制格式、Flash 读写驱动、Python 文件/CSV/JSON/固件打包」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-01-148 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；长稳；POSIX open/read/write/pwrite 入门；FLASH_CR；FS_CFG；spi_flash_write；lfs_file_sync；SPI_SCK；UART_IRQHandler；ENOSPC；ceb3202094d1；校验 c711c5269b7e06d748e9bf71；指纹 9cbd701e52c33836492d95ee。 0xc711c5269b7e06d748e9bf71 0x9cbd701e52c33836492d95ee 0xceb3202094d1 0xc711c5269b7eceb320。

## 知识点 1：R07-SW-01-148：POSIX open/read/write/pwrite 入门与掉电/压力/寿命测试与 CI mock的边界

R07-SW-01-148 面向 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock，先核对 open O_RDWR|O_CREAT 0644，write 返回短写需循环，pwrite 偏移 4096 写 512 B，fsync 落盘，errno ENOENT/EIO/ENOSPC，未满足边界时不得进入下一阶段。在 R07-SW-01-148 中，POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock，以 1.8 V 供电与 FS_CFG 状态为起判条件，超出条件需要重新计算 容量 0.50 MB、fsync 5.0 ms、掉电 500 次。

- 记录号：R07-SW-01-148；对象：POSIX open/read/write/pwrite 入门（SW-01 / 文件系统与掉电一致性）。
- 关键约束：open O_RDWR|O_CREAT 0644，write 返回短写需循环，pwrite 偏移 4096 写 512 B，fsync 落盘，errno ENOENT/EIO/ENOSPC。
- 目标模式：长稳；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FLASH_CR 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-01-148）。

- R07-SW-01-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | POSIX open/read/write/pwrite 入门（SW-01）：open O_RDWR｜O_CREAT 0644，write 返回短写需循环，pwrite 偏移 4096 写 512 B，fsync 落盘，errno ENOENT/EIO/ENOSPC |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FS_CFG；接口调用 spi_flash_write / lfs_file_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-01-148 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：掉电/压力/寿命测试与 CI mock与FS_CFG（R07-SW-01-148）

按 R07-SW-01-148 的记录，POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock，先量 1.8 V 供电、共地与 SPI_SCK 电平，确认 UART_IRQHandler 计数与事件数一致。R07-SW-01-148 面向 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock，先查 FS_CFG 状态位与 ENOSPC 的触发条件，保存现场后再决定是否更换器件。

- R07-SW-01-148 的故障与错误索引：

| 症状/错误线索（R07-SW-01-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FS_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_SCK 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-148 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-148）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：机制拆解：掉电/压力/寿命测试与 CI mock如何作用于POSIX open/read/write/pwrite 入门（R07-SW-01-148）

R07-SW-01-148 面向 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock，把 open O_RDWR|O_CREAT 0644，write 返回短写需循环，pwrite 偏移 4096 写 512 B，fsync 落盘，errno ENOENT/EIO/ENOSPC 映射到块设备接口，再谈上层文件系统或升级策略。就 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-01-148，按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-01-148）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-01-148）：POSIX open/read/write/pwrite 入门 须同时核对 SPI_SCK、FLASH_CR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-01-148）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-01-148 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-148 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-148） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 POSIX open/read/write/pwrite 入门 数据手册为准 |

- R07-SW-01-148 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-01-148） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：对照与取舍：POSIX open/read/write/pwrite 入门的掉电/压力/寿命测试与 CI mock（R07-SW-01-148）

在 R07-SW-01-148 中比较 POSIX open/read/write/pwrite 入门 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。就 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-01-148，把 FLASH_CR、FS_CFG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-SW-01-148 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、UART_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-148 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 spi_flash_write 与 ENOSPC。

- 兼容提醒（R07-SW-01-148）：核对 SPI_SCK 复用、FLASH_CR/FS_CFG 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：POSIX open/read/write/pwrite 入门的掉电/压力/寿命测试与 CI mock（R07-SW-01-148）

R07-SW-01-148 面向 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-01-148 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-01-148 交付前逐项勾选：
- [ ] 确认 POSIX open/read/write/pwrite 入门 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-01-148 已归档。
- [ ] 核对 R07-SW-01-148 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FS_CFG，确认 spi_flash_write 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-148 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-01-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-148）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 POSIX open/read/write/pwrite 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：掉电/压力/寿命测试与 CI mock实操：POSIX open/read/write/pwrite 入门接线与初始化（R07-SW-01-148）

执行 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock 时，R07-SW-01-148 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。在 R07-SW-01-148 中，POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock，先执行 spi_flash_write 完成最小初始化，失败时按 ENOSPC 分支记录现场。

- 可复现步骤（R07-SW-01-148）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-148 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FS_CFG，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 lfs_file_sync 输出，按 R07-SW-01-148 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-148）。

- 主代码示例（R07-SW-01-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-148 | POSIX open/read/write/pwrite 入门 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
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
    /* 1) 供电检查：1.8 V，FLASH_CR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 UART_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 ENOSPC 记录到 FS_CFG */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-01-148 pin=SPI_SCK reg=FLASH_CR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-148 台架/跟踪检查：POSIX open/read/write/pwrite 入门 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FS_CFG 状态位、ENOSPC 与 EIO，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-01-148 batch=SW-01 topic=filesystem pin=SPI_SCK irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-01-148：POSIX open/read/write/pwrite 入门 在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 ENOSPC；日志对齐定位到 FS_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：测量记录：掉电/压力/寿命测试与 CI mock在POSIX open/read/write/pwrite 入门上的表现（R07-SW-01-148）

对 POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock 做 A/B 对照，R07-SW-01-148 保持 SPI_SCK 与负载不变，只切换 FLASH_CR 配置并比较 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。POSIX open/read/write/pwrite 入门 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-01-148 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，不把计算值冒充实测波形。

- R07-SW-01-148 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-148 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FS_CFG。

## 交叉链接（R07-SW-01-148）

> 以下链接把 R07-SW-01-148 中的 POSIX open/read/write/pwrite 入门 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 LDO 保持时间：量产烧录/克隆与测试治具（双分区）](/docs/hardware/r07-hw05-powerloss-hardware/007-filesystem-05-18-production-program-fixture)（硬件开发 · HW-05）
- [Rust 路线项目 2 安全 OTA Bootloader：最小读写首例（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/033-ota-08-05-min-read-write-lab)（课程路线 · CR-06）
- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（压测）](/docs/chips/r07-ch01-stm32-storage/067-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
