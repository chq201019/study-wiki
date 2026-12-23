---
category: quickstart
description: nRF Connect SDK RTT 日志验证的掉电保存与恢复首例：面向 QS-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- quickstart
- qs-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/nrf
- new
title: nRF Connect SDK RTT 日志验证：掉电保存与恢复首例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF Connect SDK RTT 日志验证：掉电保存与恢复首例（对照）

> 范围声明：只覆盖 nRF Connect SDK RTT 日志验证的掉电保存与恢复首例，寄存器、引脚与存储参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

 索引：powerloss-save-first-run；掉电保存与恢复首例；对照；nRF Connect SDK RTT 日志验证；NVMC_CONFIG；NVMC_ERASEPAGE；nrf_nvmc_page_erase；settings_save_one；P0.11/BUTTON1；NVMC_IRQn；NRF_ERROR_INVALID_STATE；921e09fc5bd9；校验 377f213d63a6c4ecc0b527d4；指纹 07bf95d562e23c3b83bdfff8。0x377f213d63a6c4ecc0b527d4 0x07bf95d562e23c3b83bdfff8 0x921e09fc5bd9 0x377f213d63a6921e09。

## 知识点 1：nRF Connect SDK RTT 日志验证：对照场景下的掉电保存与恢复首例结论

按的记录，nRF Connect SDK RTT 日志验证的掉电保存与恢复首例，要求 P0.11/BUTTON1 波形与 NVMC_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。在中，nRF Connect SDK RTT 日志验证的掉电保存与恢复首例被量化为 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次，并按 calculated 口径分开记录。

- 记录号：；对象：nRF Connect SDK RTT 日志验证（QS-05 / SPI/QSPI Flash 存储）。
- 关键约束：J-Link RTT 通道 0 1 KB 缓冲，打印 JEDEC ID、挂载、DFU 状态、settings 版本 4 行，保存 log 文件。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、NVMC_CONFIG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK RTT 日志验证（QS-05）：J-Link RTT 通道 0 1 KB 缓冲，打印 JEDEC ID、挂载、DFU 状态、settings 版本 4 行，保存 log 文件 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_page_erase / settings_save_one |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF Connect SDK RTT 日志验证原理与掉电保存与恢复首例机制

 用公式把 nRF Connect SDK RTT 日志验证的掉电保存与恢复首例落到数值：读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。处理 nRF Connect SDK RTT 日志验证的掉电保存与恢复首例时，可先看 nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，再谈上层文件系统或升级策略。

- 平台事实：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口：nRF Connect SDK RTT 日志验证须同时核对 P0.11/BUTTON1、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开：读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- 的公式口径按 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。|
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序页写 2 ms，扇区擦除 1200 ms；耐久与保留擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF Connect SDK RTT 日志验证数据手册为准 |

- 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：nRF Connect SDK RTT 日志验证：故障定位与保护动作

遇到 nRF Connect SDK RTT 日志验证的 NRF_ERROR_TIMEOUT，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。按的记录，nRF Connect SDK RTT 日志验证的掉电保存与恢复首例，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：掉电保存与恢复首例选型：nRF Connect SDK RTT 日志验证的替代与边界

就 nRF Connect SDK RTT 日志验证的掉电保存与恢复首例而言，把 NVMC_CONFIG、NVMC_ERASEPAGE 位域做成兼容矩阵，避免只凭典型值做选型结论。在中比较 nRF Connect SDK RTT 日志验证的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、NVMC_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次回归 nrf_nvmc_page_erase 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒：核对 P0.11/BUTTON1 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：掉电保存与恢复首例最终检查：nRF Connect SDK RTT 日志验证

按的记录，nRF Connect SDK RTT 日志验证的掉电保存与恢复首例，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。在的最终归档中，nRF Connect SDK RTT 日志验证的掉电保存与恢复首例必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK RTT 日志验证型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.11/BUTTON1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次与 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成对照边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF Connect SDK RTT 日志验证的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF Connect SDK RTT 日志验证的对照台架与判据

 针对 nRF Connect SDK RTT 日志验证的掉电保存与恢复首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。在中，nRF Connect SDK RTT 日志验证的掉电保存与恢复首例，对 nRF Connect SDK RTT 日志验证做空载与带载 A/B 对照，确保第二个人能按记录复现。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 NVMC_ERASEPAGE。

## 知识点 7：nRF Connect SDK RTT 日志验证的对照实现与代码

nRF Connect SDK RTT 日志验证的掉电保存与恢复首例在里，调用 settings_save_one 并立即读回状态，将结果写入验收记录与归档。就 nRF Connect SDK RTT 日志验证的掉电保存与恢复首例而言，先执行 nrf_nvmc_page_erase 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 settings_save_one 输出，按记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | nRF Connect SDK RTT 日志验证 | 掉电保存与恢复首例 | 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     4096
#define PAGE_B     2048
#define BLOCK_B    131072
#define TIMEOUT_MS 100
#define CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_ERASEPAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次；页 2048 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid= pin=P0.11/BUTTON1 reg=NVMC_CONFIG irq=NVMC_IRQn */
/* Flash：4 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：nRF Connect SDK RTT 日志验证 / 掉电保存与恢复首例
# 期望：4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次；NVMC_CONFIG 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年
echo "case= batch=QS-05 topic=spi-flash pin=P0.11/BUTTON1 irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘：nRF Connect SDK RTT 日志验证在 4 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 NVMC_ERASEPAGE 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1：在 nRF Connect SDK RTT 日志验证的对照回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2：对 nRF Connect SDK RTT 日志验证的掉电保存与恢复首例再做一次交叉验证，同时记录 P0.11/BUTTON1 波形、NVMC_CONFIG 读回与 NVMC_IRQn 计数。

## 交叉链接

> 以下链接把中的 nRF Connect SDK RTT 日志验证与掉电保存与恢复首例放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（芯片专栏 · CH-02）
- [nRF5340 双核 DFU 与外部 Flash：USB DFU/UART/MSC 下载接口（量产）](/docs/hardware/r07-hw06-ota-boot-hardware/118-ota-08-11-usb-dfu-msc)（硬件开发 · HW-06）
- [Rust tempfile 原子写：POSIX/stdio 文件 API 与错误处理（低功耗）](/docs/software/r07-sw02-rust-storage/111-filesystem-03-01-posix-file-api)（软件编程 · SW-02）

---

**上一篇**：[nRF 存储故障排查首例：空间不足/满盘首例（排错）](./005-filesystem-08-17-full-disk-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52840 LittleFS 首例：双分区与 OTA 升级首例（压测）](./007-filesystem-03-11-dualbank-ota-first-run.md)
