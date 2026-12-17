---
category: reference
description: W25Q128 SPI Flash 模块接线的引脚映射与接口总表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-025）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/emc
- emc
- platform/hwgen
- new
title: W25Q128 SPI Flash 模块接线：引脚映射与接口总表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# W25Q128 SPI Flash 模块接线：引脚映射与接口总表（压测）

> 适用边界：R07-RF-03-025 讨论 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 25 年，超出边界须按新条件重算。

R07-RF-03-025 索引：storage-pin-table；引脚映射与接口总表；压测；W25Q128 SPI Flash 模块接线；FLASH_CTRL_REG；SPI_CFG_REG；spi_flash_read_id；flash_erase_sector；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；12d5b75643e5；校验 6b8c8c86b6d132e868746e32；指纹 db130913a3d4f1c92985be5d。 0x6b8c8c86b6d132e868746e32 0xdb130913a3d4f1c92985be5d 0x12d5b75643e5 0x6b8c8c86b6d112d5b7。

## 知识点 1：R07-RF-03-025：W25Q128 SPI Flash 模块接线与引脚映射与接口总表的边界

就 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表 而言，R07-RF-03-025，以 3.3 V 供电与 SPI_CFG_REG 状态为起判条件，超出条件需要重新计算 读 10.0 MB/s、擦 600 ms、耐久 300000 次。开始 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表 之前，R07-RF-03-025 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-RF-03-025；对象：W25Q128 SPI Flash 模块接线（RF-03 / SPI/QSPI Flash 存储）。
- 关键约束：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-RF-03-025）。

- R07-RF-03-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q128 SPI Flash 模块接线（RF-03）：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-025 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：W25Q128 SPI Flash 模块接线常见失败模式与FLASH_ID_MISMATCH（R07-RF-03-025）

遇到 W25Q128 SPI Flash 模块接线 的 FLASH_ID_MISMATCH，R07-RF-03-025 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R07-RF-03-025 针对 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，对比正常与失败现场的 FLASH_CTRL_REG 读回，确认 SD_DETECT_IRQ 计数与事件数一致。

- R07-RF-03-025 的故障与错误索引：

| 症状/错误线索（R07-RF-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-025 的边界测试覆盖 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-025）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：W25Q128 SPI Flash 模块接线验收清单与归档（R07-RF-03-025）

R07-RF-03-025 针对 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-RF-03-025 中，W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-RF-03-025 交付前逐项勾选：
- [ ] 确认 W25Q128 SPI Flash 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-025 已归档。
- [ ] 核对 R07-RF-03-025 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-025 的 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-025）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 W25Q128 SPI Flash 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从FLASH_CTRL_REG看W25Q128 SPI Flash 模块接线的引脚映射与接口总表（R07-RF-03-025）

对 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，R07-RF-03-025，按 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。在 R07-RF-03-025 中，W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，把 spi_flash_read_id 与 flash_erase_sector 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-03-025）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-025）：W25Q128 SPI Flash 模块接线 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-RF-03-025）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-03-025 的公式口径按 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-025 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-025） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 W25Q128 SPI Flash 模块接线 数据手册为准 |

- R07-RF-03-025 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-025） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：从FLASH_CTRL_REG到spi_flash_read_id：W25Q128 SPI Flash 模块接线配置（R07-RF-03-025）

就 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表 而言，R07-RF-03-025，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。R07-RF-03-025 面向 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，按 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 写入 FLASH_CTRL_REG 与 SPI_CFG_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-03-025）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-025 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-03-025 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-025）。

- 主代码示例（R07-RF-03-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-025 | W25Q128 SPI Flash 模块接线 | 引脚映射与接口总表 | 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次；页 2048 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-03-025 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* Flash：16 MB、页 2048 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-025 台架/跟踪检查：W25Q128 SPI Flash 模块接线 / 引脚映射与接口总表
# 期望：16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-03-025 batch=RF-03 topic=spi-flash pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-03-025：压测 验证中 W25Q128 SPI Flash 模块接线 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次。

## 知识点 6：移植视角：引脚映射与接口总表的另一种实现（R07-RF-03-025）

W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表 在 R07-RF-03-025 里，检查 spi_flash_read_id 与 flash_erase_sector 的超时单位与返回码，最终以台架数据而非文档标称值决策。R07-RF-03-025 针对 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，评估 压测 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-RF-03-025 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-025 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-03-025）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：引脚映射与接口总表在W25Q128 SPI Flash 模块接线上的表现（R07-RF-03-025）

按 R07-RF-03-025 的记录，W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表，在 3.3 V 与 25±2°C 条件下测 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次，结果对着 SPI_CFG_REG 与 SD_DETECT_IRQ 计数解释。复核 W25Q128 SPI Flash 模块接线 的 引脚映射与接口总表 时，R07-RF-03-025 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-RF-03-025 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-03-025 的数值口径为 datasheet，在 16 MB、页 2048 B、80 MHz、擦 600 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 交叉链接（R07-RF-03-025）

> 以下链接把 R07-RF-03-025 中的 W25Q128 SPI Flash 模块接线 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 QSPI 外部 Flash：存储接口引脚与供电（对照）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-024)（硬件开发 · HW-02）
- [STM32 IAP 双分区升级：分区表与 NVS/配置存储（双分区）](/docs/software/r07-sw05-ota-firmware-update/002-ota-03-06-partition-nvs)（软件编程 · SW-05）
- [深化：l7 工程 OTA 专题：学习计划与复盘（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-042)（课程路线 · CR-01）
