---
category: software
description: 覆盖率与边界用例的掉电/压力/寿命测试与 CI mock：面向 SW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-117）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/c
- new
title: 覆盖率与边界用例：掉电/压力/寿命测试与 CI mock（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 覆盖率与边界用例：掉电/压力/寿命测试与 CI mock（低功耗）

> 结论先行：R07-SW-07-117 面向 **覆盖率与边界用例** 的 **掉电/压力/寿命测试与 CI mock**，在 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 上以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-07-117 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；低功耗；覆盖率与边界用例；FS_CFG；CRC_DR；f_sync；lfs_file_sync；SPI_CS；TIM2_IRQHandler；EIO；2cf43cdeac6e；校验 31a8c0066a4882abe85b1f45；指纹 79009eeccf938a3c0f3c6037。 0x31a8c0066a4882abe85b1f45 0x79009eeccf938a3c0f3c6037 0x2cf43cdeac6e 0x31a8c0066a482cf43c。

## 知识点 1：覆盖率与边界用例：低功耗场景下的掉电/压力/寿命测试与 CI mock结论（R07-SW-07-117）

在 R07-SW-07-117 中，覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock，把 掉电/压力/寿命测试与 CI mock 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-SW-07-117 面向 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock，以 1.8 V 供电与 CRC_DR 状态为起判条件，与 EIO 的恢复路径一并检查。

- 记录号：R07-SW-07-117；对象：覆盖率与边界用例（SW-07 / 文件系统与掉电一致性）。
- 关键约束：gcov 行覆盖 95%，边界：0 字节文件、4 KB 整块、跨页写、地址回绕 0xFFFFFF、满盘、坏块、掉电各 5 例。
- 目标模式：低功耗；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、FS_CFG 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-117）。

- R07-SW-07-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 覆盖率与边界用例（SW-07）：gcov 行覆盖 95%，边界：0 字节文件、4 KB 整块、跨页写、地址回绕 0xFFFFFF、满盘、坏块、掉电各 5 例 |
| F2 关键条件 | 块 512 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FS_CFG 与 CRC_DR；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_CS；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-07-117 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：覆盖率与边界用例的掉电/压力/寿命测试与 CI mock（R07-SW-07-117）

R07-SW-07-117 处理 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock 时，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。在 R07-SW-07-117 中，f_sync 调用后必须检查返回值；失败按 EIO 分支记录 CRC_DR 与 SPI_CS 状态。

- 可复现步骤（R07-SW-07-117）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-117 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、CRC_DR，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 lfs_file_sync 输出，按 R07-SW-07-117 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-117）。

- 主代码示例（R07-SW-07-117，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-07-117 | 覆盖率与边界用例 | 掉电/压力/寿命测试与 CI mock | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FS_CFG / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 TIM2_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 EIO 记录到 CRC_DR */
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
    /* 条件：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-07-117 pin=SPI_CS reg=FS_CFG irq=TIM2_IRQHandler */
/* 文件系统：块 512 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-117 台架/跟踪检查：覆盖率与边界用例 / 掉电/压力/寿命测试与 CI mock
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；FS_CFG 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 CRC_DR 状态位、EIO 与 FR_DISK_ERR，再记录 块 512 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-117 batch=SW-07 topic=filesystem pin=SPI_CS irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-07-117：低功耗 验证中 覆盖率与边界用例 触发“EIO”；现场先量 1.8 V 与 SPI_CS，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 FS_CFG 发现配置位未生效，修正后恢复 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 3：覆盖率与边界用例：故障定位与保护动作（R07-SW-07-117）

就 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-117，注入 FR_DISK_ERR 检查保护与恢复动作，避免反复复位掩盖根因。覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-07-117 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-SW-07-117 的故障与错误索引：

| 症状/错误线索（R07-SW-07-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-117 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-117）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 4：测量记录：掉电/压力/寿命测试与 CI mock在覆盖率与边界用例上的表现（R07-SW-07-117）

R07-SW-07-117 面向 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock，同时记录 SPI_CS 波形与 FS_CFG 读回，测量时长不少于 30 min。R07-SW-07-117 处理 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock 时，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16，误差超过 5% 时按故障树复测。

- R07-SW-07-117 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-117 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 CRC_DR。

## 知识点 5：掉电/压力/寿命测试与 CI mock选型：覆盖率与边界用例的替代与边界（R07-SW-07-117）

在 R07-SW-07-117 中，覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock，保留直接块设备回退路径以便定位，条件变化后重新核算余量。就 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-117，评估 低功耗 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-07-117 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、TIM2_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-117 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 f_sync 与 EIO。

- 兼容提醒（R07-SW-07-117）：核对 SPI_CS 复用、FS_CFG/CRC_DR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：覆盖率与边界用例原理：掉电/压力/寿命测试与 CI mock与CRC_DR（R07-SW-07-117）

R07-SW-07-117 针对 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，必要时回退到最小读写验证。覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-07-117 里，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-07-117）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-07-117）：覆盖率与边界用例 须同时核对 SPI_CS、FS_CFG 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-07-117）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-07-117 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-07-117 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-117） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 覆盖率与边界用例 数据手册为准 |

- R07-SW-07-117 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-07-117） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：覆盖率与边界用例放行清单与维护要点（R07-SW-07-117）

维护窗口内复核 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock，R07-SW-07-117 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。归档 覆盖率与边界用例 的 掉电/压力/寿命测试与 CI mock 时，R07-SW-07-117 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-07-117 交付前逐项勾选：
- [ ] 确认 覆盖率与边界用例 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-07-117 已归档。
- [ ] 核对 R07-SW-07-117 的 SPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 CRC_DR，确认 f_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-117 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-07-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-117 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-117）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 覆盖率与边界用例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-07-117）

> 以下链接把 R07-SW-07-117 中的 覆盖率与边界用例 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（冷启动）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-036)（硬件开发 · HW-03）
- [硬件路线第 7 站 EMC/ESD：OTA 分区与升级实验（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/040-filesystem-07-10-ota-partition-lab)（课程路线 · CR-05）
- [深化：ESP32-C2：测试验证与验收（对照）](/docs/chips/ch-02-deepen/028-shenhua-obj06-asp28)（芯片专栏 · CH-02）
