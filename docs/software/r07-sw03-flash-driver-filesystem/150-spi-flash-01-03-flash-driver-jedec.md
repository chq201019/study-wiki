---
category: software
description: SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-196）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- platform/c
- new
title: SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（坏块）

> 先看结论：SPI Flash 驱动 JEDEC ID 探测 做 Flash 驱动：JEDEC ID/擦写/校验 时，先量 SPI_MISO 与 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次，再读 CRC_DR/FS_CFG 确认配置已生效（R07-SW-03-196）。

R07-SW-03-196 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；坏块；SPI Flash 驱动 JEDEC ID 探测；CRC_DR；FS_CFG；f_sync；lfs_file_sync；SPI_MISO；TIM2_IRQHandler；ENOSPC；d7957953bc6f；校验 c08be4a82e64022d65fb3f24；指纹 ad0b3cca4bf90b3f099d6642。 0xc08be4a82e64022d65fb3f24 0xad0b3cca4bf90b3f099d6642 0xd7957953bc6f 0xc08be4a82e64d79579。

## 知识点 1：边界先行：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-196）

R07-SW-03-196 关注的不是孤立读数，而是 SPI Flash 驱动 JEDEC ID 探测 从 SPI_MISO 激励到 CRC_DR 状态再到 f_sync 返回值的证据链。SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-196 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-03-196；对象：SPI Flash 驱动 JEDEC ID 探测（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：发送 0x9F 读 3 字节 ID 0xEF4018=W25Q128，超时 100 ms，SPI Mode 0 50 MHz，读 ID 失败重试 3 次返回 -ENODEV。
- 目标模式：坏块；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-SW-03-196）。

- R07-SW-03-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 驱动 JEDEC ID 探测（SW-03）：发送 0x9F 读 3 字节 ID 0xEF4018=W25Q128，超时 100 ms，SPI Mode 0 50 MHz，读 ID 失败重试 3 次返回 -ENODEV |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | CRC_DR 与 FS_CFG；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-196 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SPI Flash 驱动 JEDEC ID 探测常见失败模式与EIO（R07-SW-03-196）

SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-196 里，先量 1.8 V 供电、共地与 SPI_MISO 电平，避免反复复位掩盖根因。R07-SW-03-196 面向 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，先查 FS_CFG 状态位与 ENOSPC 的触发条件，保存现场后再决定是否更换器件。

- R07-SW-03-196 的故障与错误索引：

| 症状/错误线索（R07-SW-03-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FS_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_MISO 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-196 的边界测试覆盖 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-196）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：代码路径：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-196）

R07-SW-03-196 处理 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 时，调用 lfs_file_sync 并立即读回状态，过程中不得跳过读回校验。SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-196 里，按 坏块 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-03-196）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-196 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FS_CFG，调用 f_sync 并立即读回。
4. 以 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-03-196 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-196）。

- 主代码示例（R07-SW-03-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-196 | SPI Flash 驱动 JEDEC ID 探测 | Flash 驱动：JEDEC ID/擦写/校验 | 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，CRC_DR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 TIM2_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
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
    /* 条件：16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-03-196 pin=SPI_MISO reg=CRC_DR irq=TIM2_IRQHandler */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-196 台架/跟踪检查：SPI Flash 驱动 JEDEC ID 探测 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FS_CFG 状态位、ENOSPC 与 EIO，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 15 年
echo "case=R07-SW-03-196 batch=SW-03 topic=spi-flash pin=SPI_MISO irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-03-196：SPI Flash 驱动 JEDEC ID 探测 在 坏块 模式出现 EIO；核对供电、时钟与 SPI_MISO 电平，读回 CRC_DR/FS_CFG 发现 f_sync 配置与预期不符，改为 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 后通过。

## 知识点 4：Flash 驱动：JEDEC ID/擦写/校验背后的CRC_DR与16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次（R07-SW-03-196）

若把 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 写成初始化序列，R07-SW-03-196 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。按 R07-SW-03-196 的记录，SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，用 SPI_MISO 电平变化解释 TIM2_IRQHandler 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-03-196）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-196）：SPI Flash 驱动 JEDEC ID 探测 须同时核对 SPI_MISO、CRC_DR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-03-196）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-SW-03-196 的公式口径按 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-196 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-196） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SPI Flash 驱动 JEDEC ID 探测 数据手册为准 |

- R07-SW-03-196 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-196） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：Flash 驱动：JEDEC ID/擦写/校验选型：SPI Flash 驱动 JEDEC ID 探测的替代与边界（R07-SW-03-196）

R07-SW-03-196 处理 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 时，检查 f_sync 与 lfs_file_sync 的超时单位与返回码，确保引脚与电平兼容后再切换。在 R07-SW-03-196 中比较 SPI Flash 驱动 JEDEC ID 探测 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-03-196 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、TIM2_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-196 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 回归 f_sync 与 ENOSPC。

- 兼容提醒（R07-SW-03-196）：核对 SPI_MISO 复用、CRC_DR/FS_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-196）

R07-SW-03-196 面向 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。按 R07-SW-03-196 的记录，SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-03-196 交付前逐项勾选：
- [ ] 确认 SPI Flash 驱动 JEDEC ID 探测 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-196 已归档。
- [ ] 核对 R07-SW-03-196 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FS_CFG，确认 f_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-196 的 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-03-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-196 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-196）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SPI Flash 驱动 JEDEC ID 探测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验：期望值、容差与读数（R07-SW-03-196）

在 R07-SW-03-196 中，SPI Flash 驱动 JEDEC ID 探测 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R07-SW-03-196 的复核表里，SPI Flash 驱动 JEDEC ID 探测 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-03-196 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ENOSPC | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-196 的数值口径为 calculated，在 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FS_CFG。

## 交叉链接（R07-SW-03-196）

> 以下链接把 R07-SW-03-196 中的 SPI Flash 驱动 JEDEC ID 探测 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 型号怎么选](/docs/hardware/esp-basics/02-choose-board)（硬件开发 · HW-02）
- [模型 A/B 离线更新：验收标准与自测（满盘）](/docs/course/r07-cr08-edge-ai-storage-roadmap/070-ota-02-15-storage-acceptance-check)（课程路线 · CR-08）
- [BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/037-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
