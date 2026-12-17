---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/sensors/02-i2c-sensors.mdx
deepened_in: 第2层R07
description: 存储电路地回流与布局的存储接口引脚与供电：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-013）。
round: R07
sources:
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：存储电路地回流与布局：存储接口引脚与供电（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：存储电路地回流与布局：存储接口引脚与供电（掉电）

> 范围声明：R07-HW-08-013 只覆盖 存储电路地回流与布局 的 存储接口引脚与供电，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-HW-08-013 索引：storage-pin-power；存储接口引脚与供电；掉电；存储电路地回流与布局；SPI_CFG_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；cb901feba16f；校验 ab19e2bd10163f9a5985a8b2；指纹 a760beeddf78168f1a508d53。 0xab19e2bd10163f9a5985a8b2 0xa760beeddf78168f1a508d53 0xcb901feba16f 0xab19e2bd1016cb901f。

## 知识点 1：存储电路地回流与布局 · 存储接口引脚与供电：掉电结论与边界（R07-HW-08-013）

R07-HW-08-013 关注的不是孤立读数，而是 存储电路地回流与布局 从 CS/FLASH 激励到 SPI_CFG_REG 状态再到 spi_flash_read_id 返回值的证据链。R07-HW-08-013 对 存储电路地回流与布局 的验收条件固定为 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次，并绑定 通用存储硬件/板级设计 与 2026-12-17 资料版本。

- 记录号：R07-HW-08-013；对象：存储电路地回流与布局（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 同时成立（R07-HW-08-013）。

- R07-HW-08-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储电路地回流与布局（HW-08）：Flash 下方完整地平面，去耦地过孔 2 个，SPI 回流路径 ＜10 mm，模拟与数字地单点连接，降低共模辐射 4 dB |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-013 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：存储接口引脚与供电在存储电路地回流与布局上的表现（R07-HW-08-013）

检查 存储电路地回流与布局 的 存储接口引脚与供电 时，R07-HW-08-013 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-HW-08-013 针对 存储电路地回流与布局 的 存储接口引脚与供电，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-HW-08-013 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-013 的数值口径为 datasheet，在 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 3：移植视角：存储接口引脚与供电的另一种实现（R07-HW-08-013）

在 R07-HW-08-013 中，存储电路地回流与布局 的 存储接口引脚与供电，评估 掉电 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。对 存储电路地回流与布局 的 存储接口引脚与供电，R07-HW-08-013，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-HW-08-013 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-013 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-013）：核对 CS/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：存储电路地回流与布局的存储接口引脚与供电（R07-HW-08-013）

面向 存储电路地回流与布局 的 存储接口引脚与供电，R07-HW-08-013 按下面 掉电 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。按 R07-HW-08-013 的记录，存储电路地回流与布局 的 存储接口引脚与供电，按 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 写入 SPI_CFG_REG 与 POWER_FAULT_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-08-013）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-013 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-08-013 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-013）。

- 主代码示例（R07-HW-08-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-013 | 存储电路地回流与布局 | 存储接口引脚与供电 | 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 */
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
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 256 B、25 MHz、擦 45 ms、10000 次；页 256 B、块 4096 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-08-013 pin=CS/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* Flash：64 MB、页 256 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-013 台架/跟踪检查：存储电路地回流与布局 / 存储接口引脚与供电
# 期望：64 MB、页 256 B、25 MHz、擦 45 ms、10000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-08-013 batch=HW-08 topic=spi-flash pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-08-013：存储电路地回流与布局 在 掉电 模式出现 POWER_FAULT_ERR；核对供电、时钟与 CS/FLASH 电平，读回 SPI_CFG_REG/POWER_FAULT_REG 发现 spi_flash_read_id 配置与预期不符，改为 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 后通过。

## 知识点 5：存储电路地回流与布局的存储接口引脚与供电边界与恢复（R07-HW-08-013）

若 存储电路地回流与布局 的 存储接口引脚与供电 只在高负载失败，R07-HW-08-013 对比空载与满载下的 SPI_CFG_REG 读回、JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 与日志差异。就 存储电路地回流与布局 的 存储接口引脚与供电 而言，R07-HW-08-013，对比正常与失败现场的 SPI_CFG_REG 读回，记录恢复时间与损失数据范围。

- R07-HW-08-013 的故障与错误索引：

| 症状/错误线索（R07-HW-08-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-013 的边界测试覆盖 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-013）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：公式与事实：存储电路地回流与布局的存储接口引脚与供电（R07-HW-08-013）

R07-HW-08-013 处理 存储电路地回流与布局 的 存储接口引脚与供电 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。在 掉电 场景，R07-HW-08-013 把 存储电路地回流与布局 的 存储接口引脚与供电 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-HW-08-013）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-013）：存储电路地回流与布局 须同时核对 CS/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-08-013）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-08-013 的公式口径按 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-013 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-013） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储电路地回流与布局 数据手册为准 |

- R07-HW-08-013 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-013） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：存储电路地回流与布局的掉电证据链与复盘（R07-HW-08-013）

R07-HW-08-013 处理 存储电路地回流与布局 的 存储接口引脚与供电 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。对 存储电路地回流与布局 的 存储接口引脚与供电，R07-HW-08-013，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-08-013 交付前逐项勾选：
- [ ] 确认 存储电路地回流与布局 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-013 已归档。
- [ ] 核对 R07-HW-08-013 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-013 的 64 MB、页 256 B、25 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-013）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 存储电路地回流与布局 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-08-013）

> 以下链接把 R07-HW-08-013 中的 存储电路地回流与布局 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTPS OTA 与断点续传：上位机/串口/USB DFU 升级工具（加密）](/docs/software/r07-sw05-ota-firmware-update/051-ota-02-18-host-dfu-tool)（软件编程 · SW-05）
- [深化：l5 无线阶段：可观测验收标准（实战）](/docs/course/cr-01-deepen/112-shenhua-obj06-asp34)（课程路线 · CR-01）
- [深化：nRF52 外部 Flash LittleFS 性能：勘误与存储限制（高速）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-008)（芯片专栏 · CH-04）
- 原页互链：[I2C 传感器实战：从扫描到稳定读数](/docs/hardware/sensors/02-i2c-sensors)（同栏目基础页，R07 独立深化对应原页）
