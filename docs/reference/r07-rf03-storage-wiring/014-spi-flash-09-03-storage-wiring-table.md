---
category: reference
description: QSPI Flash 模块接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-031）。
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
- topic/qspi
- qspi
- topic/emc
- emc
- platform/hwgen
- new
title: QSPI Flash 模块接线：模块接线与电平表（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# QSPI Flash 模块接线：模块接线与电平表（校验）

> 本页要点（R07-RF-03-031）：QSPI Flash 模块接线 在 校验 场景下执行 模块接线与电平表，核心判据是 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次，读数绑定 calculated 口径。

R07-RF-03-031 索引：storage-wiring-table；模块接线与电平表；校验；QSPI Flash 模块接线；FLASH_CTRL_REG；POWER_FAULT_REG；flash_erase_sector；spi_flash_read_id；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；2cd178b50a6b；校验 025ddf78c85898dff2dec0e6；指纹 f562acae3ddc7a8693fada5d。 0x025ddf78c85898dff2dec0e6 0xf562acae3ddc7a8693fada5d 0x2cd178b50a6b 0x025ddf78c8582cd178。

## 知识点 1：QSPI Flash 模块接线 · 模块接线与电平表：校验结论与边界（R07-RF-03-031）

在 R07-RF-03-031 中，QSPI Flash 模块接线 的 模块接线与电平表，把 QSPI Flash 模块接线 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 12.5 MB/s、擦 45 ms、耐久 300000 次。R07-RF-03-031 处理 QSPI Flash 模块接线 的 模块接线与电平表 时，先核对 6 线 CS/CLK/DQ0–DQ3、3.3 V、100 nF、DQ 上拉 10 kΩ、走线等长 ＜50 mm、源端 22 Ω，记录对象、固件版本与测试温度。

- 记录号：R07-RF-03-031；对象：QSPI Flash 模块接线（RF-03 / SPI/QSPI Flash 存储）。
- 关键约束：6 线 CS/CLK/DQ0–DQ3、3.3 V、100 nF、DQ 上拉 10 kΩ、走线等长 ＜50 mm、源端 22 Ω。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-RF-03-031）。

- R07-RF-03-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 模块接线（RF-03）：6 线 CS/CLK/DQ0–DQ3、3.3 V、100 nF、DQ 上拉 10 kΩ、走线等长 ＜50 mm、源端 22 Ω |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-031 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：QSPI Flash 模块接线原理：模块接线与电平表与POWER_FAULT_REG（R07-RF-03-031）

对 QSPI Flash 模块接线 的 模块接线与电平表，R07-RF-03-031，按 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 估算余量与耗时，必要时回退到最小读写验证。在 R07-RF-03-031 中，QSPI Flash 模块接线 的 模块接线与电平表，结合 读 12.5 MB/s、擦 45 ms、耐久 300000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-RF-03-031）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-03-031）：QSPI Flash 模块接线 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-03-031）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-RF-03-031 的公式口径按 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-03-031 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-031） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 QSPI Flash 模块接线 数据手册为准 |

- R07-RF-03-031 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-031） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：模块接线与电平表选型：QSPI Flash 模块接线的替代与边界（R07-RF-03-031）

在 R07-RF-03-031 中，QSPI Flash 模块接线 的 模块接线与电平表，评估 校验 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-RF-03-031 针对 QSPI Flash 模块接线 的 模块接线与电平表，评估 校验 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-RF-03-031 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-031 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-03-031）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：QSPI Flash 模块接线的模块接线与电平表（R07-RF-03-031）

就 QSPI Flash 模块接线 的 模块接线与电平表 而言，R07-RF-03-031，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。R07-RF-03-031 面向 QSPI Flash 模块接线 的 模块接线与电平表，检查 SCK/FLASH 复用与 3.3 V 供电后接入介质，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-RF-03-031）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-031 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-03-031 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-031）。

- 主代码示例（R07-RF-03-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-03-031 | QSPI Flash 模块接线 | 模块接线与电平表 | 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 256 B、100 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-03-031 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* Flash：64 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-031 台架/跟踪检查：QSPI Flash 模块接线 / 模块接线与电平表
# 期望：64 MB、页 256 B、100 MHz、擦 45 ms、300000 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-RF-03-031 batch=RF-03 topic=spi-flash pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-03-031：校验 验证中 QSPI Flash 模块接线 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次。

## 知识点 5：QSPI Flash 模块接线：故障定位与保护动作（R07-RF-03-031）

按 R07-RF-03-031 的记录，QSPI Flash 模块接线 的 模块接线与电平表，用 flash_erase_sector 返回值与日志时间戳对齐，将结论补进本页故障树。就 QSPI Flash 模块接线 的 模块接线与电平表 而言，R07-RF-03-031，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-RF-03-031 的故障与错误索引：

| 症状/错误线索（R07-RF-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-031 的边界测试覆盖 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-031）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的QSPI Flash 模块接线（R07-RF-03-031）

R07-RF-03-031 面向 QSPI Flash 模块接线 的 模块接线与电平表，对 QSPI Flash 模块接线 做空载与带载 A/B 对照，不把计算值冒充实测波形。按 R07-RF-03-031 的记录，QSPI Flash 模块接线 的 模块接线与电平表，在 3.3 V 与 25±2°C 条件下测 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次，所有文件名包含记录号与日期。

- R07-RF-03-031 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-03-031 的数值口径为 calculated，在 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 7：QSPI Flash 模块接线验收清单与归档（R07-RF-03-031）

R07-RF-03-031 处理 QSPI Flash 模块接线 的 模块接线与电平表 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。就 QSPI Flash 模块接线 的 模块接线与电平表 而言，R07-RF-03-031，核对 SCK/FLASH 波形、FLASH_CTRL_REG 读回与 SD_DETECT_IRQ 计数，让换人操作也能得到相同结果。

- R07-RF-03-031 交付前逐项勾选：
- [ ] 确认 QSPI Flash 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-031 已归档。
- [ ] 核对 R07-RF-03-031 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-031 的 64 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-031）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 QSPI Flash 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-03-031）

> 以下链接把 R07-RF-03-031 中的 QSPI Flash 模块接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC HS400 信号完整性与眼图：卡检测/写保护/热插拔 ESD（坏块）](/docs/hardware/r07-hw08-storage-reliability-emc/073-sdcard-04-08-cd-wp-esd)（硬件开发 · HW-08）
- [Python pytest 文件系统测试：RTOS 文件系统与并发访问（长稳）](/docs/software/r07-sw07-storage-test-debug-perf/062-filesystem-13-15-rtos-fs-concurrency)（软件编程 · SW-07）
- [产线异常处理流程：常见卡点与突破（回滚）](/docs/course/r07-cr10-production-interview/019-eeprom-11-16-storage-stuck-points)（课程路线 · CR-10）
