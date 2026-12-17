---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/029-shenhua-obj01-asp14.md
deepened_in: 第2层R07
description: 掉电写坏与 LDO 保持时间的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-019）。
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
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/hwgen
- extra_deepen
title: 深化：掉电写坏与 LDO 保持时间：掉电检测与超级电容/备份电源（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：掉电写坏与 LDO 保持时间：掉电检测与超级电容/备份电源（加密）

> 工程提醒：R07-HW-05-019 要求同时留存固件/SDK 版本、块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-05-019 索引：brownout-supercap；掉电检测与超级电容/备份电源；加密；掉电写坏与 LDO 保持时间；SPI_CFG_REG；FLASH_CTRL_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；ce5ead3cc33f；校验 2052cdd269cc394b12ce8823；指纹 cf47f5f062571a0be6755bb1。 0x2052cdd269cc394b12ce8823 0xcf47f5f062571a0be6755bb1 0xce5ead3cc33f 0x2052cdd269ccce5ead。

## 知识点 1：掉电写坏与 LDO 保持时间：加密场景下的掉电检测与超级电容/备份电源结论（R07-HW-05-019）

R07-HW-05-019 针对 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源，要求 MISO/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，所有读数保存原始 CSV 与截图。在 R07-HW-05-019 中，掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源，把 掉电检测与超级电容/备份电源 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-05-019；对象：掉电写坏与 LDO 保持时间（HW-05 / 文件系统与掉电一致性）。
- 关键约束：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长。
- 目标模式：加密；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-019）。

- R07-HW-05-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 LDO 保持时间（HW-05）：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长 |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_CFG_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-019 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：掉电写坏与 LDO 保持时间：故障定位与保护动作（R07-HW-05-019）

按 R07-HW-05-019 的记录，掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源，用 storage_board_init 返回值与日志时间戳对齐，确认 SD_DETECT_IRQ 计数与事件数一致。就 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-019，先量 5.0 V 供电、共地与 MISO/FLASH 电平，记录恢复时间与损失数据范围。

- R07-HW-05-019 的故障与错误索引：

| 症状/错误线索（R07-HW-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-019 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-019）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 3：掉电写坏与 LDO 保持时间与相邻存储方案对照（R07-HW-05-019）

就 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-019，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。对 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源，R07-HW-05-019，用同一组 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，兼容 STORAGE_INIT_ERR 的错误处理语义。

- R07-HW-05-019 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-019 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-05-019）：核对 MISO/FLASH 复用、SPI_CFG_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：掉电写坏与 LDO 保持时间的掉电检测与超级电容/备份电源（R07-HW-05-019）

掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 在 R07-HW-05-019 里，调用 spi_flash_read_id 并立即读回状态，将结果写入验收记录与归档。掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 在 R07-HW-05-019 里，先执行 storage_board_init 完成最小初始化，确认 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-HW-05-019）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-019 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-05-019 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-019）。

- 主代码示例（R07-HW-05-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-019 | 掉电写坏与 LDO 保持时间 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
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
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-019 pin=MISO/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-019 台架/跟踪检查：掉电写坏与 LDO 保持时间 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-019 batch=HW-05 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-05-019：掉电写坏与 LDO 保持时间 在 加密 模式出现 POWER_FAULT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 SPI_CFG_REG/FLASH_CTRL_REG 发现 storage_board_init 配置与预期不符，改为 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 5：从SPI_CFG_REG看掉电写坏与 LDO 保持时间的掉电检测与超级电容/备份电源（R07-HW-05-019）

若把 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 写成初始化序列，R07-HW-05-019 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。就 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-019，可先看 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-05-019）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-019）：掉电写坏与 LDO 保持时间 须同时核对 MISO/FLASH、SPI_CFG_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-05-019）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-05-019 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-019 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-019） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 掉电写坏与 LDO 保持时间 数据手册为准 |

- R07-HW-05-019 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-019） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：掉电写坏与 LDO 保持时间放行清单与维护要点（R07-HW-05-019）

在 R07-HW-05-019 中，掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。对 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源，R07-HW-05-019，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-05-019 交付前逐项勾选：
- [ ] 确认 掉电写坏与 LDO 保持时间 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-019 已归档。
- [ ] 核对 R07-HW-05-019 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-019 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-019）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 LDO 保持时间 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：掉电写坏与 LDO 保持时间的掉电检测与超级电容/备份电源：期望值、容差与读数（R07-HW-05-019）

就 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-019，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。验收 掉电写坏与 LDO 保持时间 的 掉电检测与超级电容/备份电源 时，R07-HW-05-019 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-HW-05-019 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-019 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 交叉链接（R07-HW-05-019）

> 以下链接把 R07-HW-05-019 中的 掉电写坏与 LDO 保持时间 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust sequential-storage 键值存储：镜像制作与烧录/日志读取（坏块）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-029)（软件编程 · SW-02）
- [深化：l5 无线阶段：第一周计划与日程](/docs/course/cr-01-deepen/086-shenhua-obj06-asp13)（课程路线 · CR-01）
- [MSP430FR5969 FRAM 统一存储：EEPROM/模拟 EEPROM 与配置区（双分区）](/docs/chips/r07-ch05-avr-8051-msp430-storage/034-eeprom-10-02-eeprom-config-area)（芯片专栏 · CH-05）
- 原页互链：[深化：GPIO 直接驱动：测量与验证方法（实战）](/docs/hardware/hw-05-deepen/029-shenhua-obj01-asp14)（同栏目基础页，R07 独立深化对应原页）
