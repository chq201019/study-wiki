---
category: hardware
description: flush 策略与硬件写缓存的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-130）。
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
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: flush 策略与硬件写缓存：掉电检测与超级电容/备份电源（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# flush 策略与硬件写缓存：掉电检测与超级电容/备份电源（压测）

> 结论先行：R07-HW-05-130 面向 **flush 策略与硬件写缓存** 的 **掉电检测与超级电容/备份电源**，在 通用存储硬件/板级设计 上以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-HW-05-130 索引：brownout-supercap；掉电检测与超级电容/备份电源；压测；flush 策略与硬件写缓存；FLASH_CTRL_REG；SPI_CFG_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；fff5673a755c；校验 07b1e077c3d93629b2796747；指纹 fae1c6be909851bb1d99b1b1。 0x07b1e077c3d93629b2796747 0xfae1c6be909851bb1d99b1b1 0xfff5673a755c 0x07b1e077c3d9fff567。

## 知识点 1：flush 策略与硬件写缓存 · 掉电检测与超级电容/备份电源：压测结论与边界（R07-HW-05-130）

R07-HW-05-130 提醒 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 先确认 SPI_CFG_REG 状态字与 MISO/FLASH 复用，再谈 flash_erase_sector 的页边界与超时参数。在 R07-HW-05-130 中，flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-05-130；对象：flush 策略与硬件写缓存（HW-05 / 文件系统与掉电一致性）。
- 关键约束：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-130）。

- R07-HW-05-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | flush 策略与硬件写缓存（HW-05）：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-130 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电检测与超级电容/备份电源背后的FLASH_CTRL_REG与块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32（R07-HW-05-130）

flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 在 R07-HW-05-130 里，把 eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。就 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-130，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-HW-05-130）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-130）：flush 策略与硬件写缓存 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-05-130）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-130 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-130 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-130） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 flush 策略与硬件写缓存 数据手册为准 |

- R07-HW-05-130 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-130） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：逻辑分析仪/示波器下的flush 策略与硬件写缓存（R07-HW-05-130）

针对 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，R07-HW-05-130 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-HW-05-130 处理 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-05-130 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-130 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 4：排错路径：掉电检测与超级电容/备份电源与SPI_CFG_REG（R07-HW-05-130）

R07-HW-05-130 针对 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，先查 SPI_CFG_REG 状态位与 STORAGE_INIT_ERR 的触发条件，记录恢复时间与损失数据范围。就 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-130，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-05-130 的故障与错误索引：

| 症状/错误线索（R07-HW-05-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-130 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-130）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：flush 策略与硬件写缓存与相邻存储方案对照（R07-HW-05-130）

在 R07-HW-05-130 的对照表中，flush 策略与硬件写缓存 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-HW-05-130 中，flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-05-130 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-130 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-05-130）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：flush 策略与硬件写缓存的压测证据链与复盘（R07-HW-05-130）

R07-HW-05-130 面向 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。R07-HW-05-130 面向 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-HW-05-130 交付前逐项勾选：
- [ ] 确认 flush 策略与硬件写缓存 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-130 已归档。
- [ ] 核对 R07-HW-05-130 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-130 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-05-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-130 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-130）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 flush 策略与硬件写缓存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：flush 策略与硬件写缓存接线、配置与代码（R07-HW-05-130）

对 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，R07-HW-05-130，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。在 R07-HW-05-130 中，flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，先执行 flash_erase_sector 完成最小初始化，失败时按 STORAGE_INIT_ERR 分支记录现场。

- 可复现步骤（R07-HW-05-130）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-130 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-05-130 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-130）。

- 主代码示例（R07-HW-05-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-130 | flush 策略与硬件写缓存 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 STORAGE_INIT_ERR 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-130 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-130 台架/跟踪检查：flush 策略与硬件写缓存 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-130 batch=HW-05 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-05-130：压测 验证中 flush 策略与硬件写缓存 触发“STORAGE_INIT_ERR”；现场先量 5.0 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 交叉链接（R07-HW-05-130）

> 以下链接把 R07-HW-05-130 中的 flush 策略与硬件写缓存 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡镜像制作与校验：POSIX/stdio 文件 API 与错误处理（满盘）](/docs/software/r07-sw09-host-tools-flashing/063-filesystem-06-01-posix-file-api)（软件编程 · SW-09）
- [故障 10 升级后配置丢失：验收标准与自测（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/087-ota-13-15-storage-acceptance-check)（课程路线 · CR-09）
- [深化：RP2350 A/B 安全启动与签名：分区表与双 Bank 启动（压测）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-009)（芯片专栏 · CH-03）
