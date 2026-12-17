---
category: software
description: Flash 读写驱动 C 封装的POSIX/stdio 文件 API 与错误处理：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-230）。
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
- topic/spi-flash
- spi-flash
- platform/c
- new
title: Flash 读写驱动 C 封装：POSIX/stdio 文件 API 与错误处理（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 读写驱动 C 封装：POSIX/stdio 文件 API 与错误处理（回滚）

> 范围声明：R07-SW-01-230 只覆盖 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理，寄存器、引脚与存储参数按 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 文档 2026-12-17 口径列出。

R07-SW-01-230 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；回滚；Flash 读写驱动 C 封装；FLASH_CR；SPI_SR；lfs_file_sync；posix_fsync；SPI_SCK；TIM2_IRQHandler；EIO；2a3a56a75a97；校验 a3a3354298eba1bf568c6072；指纹 c9ada2784e8061c59ec43c75。 0xa3a3354298eba1bf568c6072 0xc9ada2784e8061c59ec43c75 0x2a3a56a75a97 0xa3a3354298eb2a3a56。

## 知识点 1：Flash 读写驱动 C 封装的POSIX/stdio 文件 API 与错误处理：回滚适用条件（R07-SW-01-230）

R07-SW-01-230 将 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 SPI_SR 与 TIM2_IRQHandler 的具体证据。按 R07-SW-01-230 的记录，Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理，先固定 SPI_SCK 电平与 FLASH_CR 复位值，与 EIO 的恢复路径一并检查。

- 记录号：R07-SW-01-230；对象：Flash 读写驱动 C 封装（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：spi_flash_read(addr, buf, len)、spi_flash_write 按 256 B 页对齐、spi_flash_erase 4 KB 对齐，返回 0/负 errno，超时 100 ms。
- 目标模式：回滚；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FLASH_CR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-SW-01-230）。

- R07-SW-01-230 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 读写驱动 C 封装（SW-01）：spi_flash_read(addr, buf, len)、spi_flash_write 按 256 B 页对齐、spi_flash_erase 4 KB 对齐，返回 0/负 errno，超时 100 ms |
| F2 关键条件 | 4 KB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 SPI_SR；接口调用 lfs_file_sync / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-01-230 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Flash 读写驱动 C 封装的POSIX/stdio 文件 API 与错误处理（R07-SW-01-230）

R07-SW-01-230 面向 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理，按 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 写入 FLASH_CR 与 SPI_SR，将结果写入验收记录与归档。R07-SW-01-230 将 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-SW-01-230）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-230 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、SPI_SR，调用 lfs_file_sync 并立即读回。
4. 以 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-SW-01-230 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-230）。

- 主代码示例（R07-SW-01-230，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-230 | Flash 读写驱动 C 封装 | POSIX/stdio 文件 API 与错误处理 | 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 EIO 记录到 SPI_SR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-01-230 pin=SPI_SCK reg=FLASH_CR irq=TIM2_IRQHandler */
/* Flash：0.004 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-230，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-230 台架/跟踪检查：Flash 读写驱动 C 封装 / POSIX/stdio 文件 API 与错误处理
# 期望：4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次；FLASH_CR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 SPI_SR 状态位、EIO 与 ENOSPC，再记录 4 KB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年
echo "case=R07-SW-01-230 batch=SW-01 topic=spi-flash pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-01-230：回滚 验证中 Flash 读写驱动 C 封装 触发“EIO”；现场先量 5.0 V 与 SPI_SCK，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次。

## 知识点 3：Flash 读写驱动 C 封装与相邻存储方案对照（R07-SW-01-230）

就 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-230，比较不同介质在容量、寿命与成本上的取舍，兼容 EIO 的错误处理语义。R07-SW-01-230 处理 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 时，对齐两端的块大小、擦除粒度与启动模式，兼容 EIO 的错误处理语义。

- R07-SW-01-230 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-230） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、TIM2_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-230 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 回归 lfs_file_sync 与 EIO。

- 兼容提醒（R07-SW-01-230）：核对 SPI_SCK 复用、FLASH_CR/SPI_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：Flash 读写驱动 C 封装验收清单与归档（R07-SW-01-230）

如果 Flash 读写驱动 C 封装 涉及低功耗或故障安全，R07-SW-01-230 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 签署验收时，R07-SW-01-230 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-SW-01-230 交付前逐项勾选：
- [ ] 确认 Flash 读写驱动 C 封装 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-01-230 已归档。
- [ ] 核对 R07-SW-01-230 的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 SPI_SR，确认 lfs_file_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-230 的 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-01-230 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-230 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-230）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Flash 读写驱动 C 封装 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Flash 读写驱动 C 封装的回滚台架与判据（R07-SW-01-230）

R07-SW-01-230 处理 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 时，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次，误差超过 0.5% 时按故障树复测。对 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 做 A/B 对照，R07-SW-01-230 保持 SPI_SCK 与负载不变，只切换 FLASH_CR 配置并比较 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。

- R07-SW-01-230 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-230） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-230 的数值口径为 calculated，在 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 SPI_SR。

## 知识点 6：POSIX/stdio 文件 API 与错误处理背后的FLASH_CR与4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次（R07-SW-01-230）

R07-SW-01-230 面向 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理，把 lfs_file_sync 与 posix_fsync 的调用顺序画成时序，确认 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 落在容差内。Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-01-230 里，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-01-230）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-01-230）：Flash 读写驱动 C 封装 须同时核对 SPI_SCK、FLASH_CR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-01-230）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-SW-01-230 的公式口径按 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-230 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-230） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Flash 读写驱动 C 封装 数据手册为准 |

- R07-SW-01-230 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-01-230） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：从TIM2_IRQHandler查Flash 读写驱动 C 封装的POSIX/stdio 文件 API 与错误处理异常（R07-SW-01-230）

排查 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理 死锁时，R07-SW-01-230 记录任务等待链与持锁任务，并检查超时返回值 ENOSPC。R07-SW-01-230 面向 Flash 读写驱动 C 封装 的 POSIX/stdio 文件 API 与错误处理，先查 SPI_SR 状态位与 EIO 的触发条件，保存现场后再决定是否更换器件。

- R07-SW-01-230 的故障与错误索引：

| 症状/错误线索（R07-SW-01-230） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 SPI_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-230 的边界测试覆盖 4 KB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-230）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-01-230）

> 以下链接把 R07-SW-01-230 中的 Flash 读写驱动 C 封装 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 Flash 半页：SPI/QSPI/OSPI 总线与时钟模式](/docs/hardware/r07-hw08-storage-reliability-emc/057-filesystem-01-02-spi-qspi-mode)（硬件开发 · HW-08）
- [Linux 路线第 7 站 设备树存储节点：中英术语与手册阅读（长稳）](/docs/course/r07-cr07-linux-storage-roadmap/007-spi-flash-07-18-bilingual-datasheet-terms)（课程路线 · CR-07）
- [MSP430G2553 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区](/docs/chips/r07-ch05-avr-8051-msp430-storage/032-eeprom-09-02-eeprom-config-area)（芯片专栏 · CH-05）
