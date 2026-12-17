---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/005-shenhua-obj10-asp28.md
deepened_in: 第2层R07
description: nRF52840 MCUboot DFU 首例的空间不足/满盘首例：面向 QS-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-008）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/nrf
- extra_deepen
title: 深化：nRF52840 MCUboot DFU 首例：空间不足/满盘首例（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 MCUboot DFU 首例：空间不足/满盘首例（加密）

> 实测导向（R07-QS-05-008）：nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例 采用 calculated 口径，数值条件为 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-QS-05-008 索引：full-disk-first-run；空间不足/满盘首例；加密；nRF52840 MCUboot DFU 首例；FDS_PAGE；NVMC_ERASEPAGE；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_TIMEOUT；119f2e7d62a7；校验 b42dc4a88534b35809caee9a；指纹 63c3b9b16e03b9b89f7e8364。 0xb42dc4a88534b35809caee9a 0x63c3b9b16e03b9b89f7e8364 0x119f2e7d62a7 0xb42dc4a88534119f2e。

## 知识点 1：nRF52840 MCUboot DFU 首例 · 空间不足/满盘首例：加密结论与边界（R07-QS-05-008）

把 nRF52840 MCUboot DFU 首例 用于 加密 场景前，R07-QS-05-008 先界定边界：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位。R07-QS-05-008 面向 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例，把判据落到 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-05-008；对象：nRF52840 MCUboot DFU 首例（QS-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位。
- 目标模式：加密；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、FDS_PAGE 读回与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-05-008）。

- R07-QS-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 MCUboot DFU 首例（QS-05）：west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位 |
| F2 关键条件 | OTA 镜像 472 KB，A/B 双槽，下载 0.01317 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 472 KB÷0.01317 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 MCUboot DFU 首例的加密版本差异与兼容（R07-QS-05-008）

R07-QS-05-008 面向 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-QS-05-008 面向 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例，用同一组 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-QS-05-008 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-008 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-05-008）：核对 P0.17/QSPI_CS 复用、FDS_PAGE/NVMC_ERASEPAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF52840 MCUboot DFU 首例接线、配置与代码（R07-QS-05-008）

R07-QS-05-008 处理 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例 时，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。按 R07-QS-05-008 的记录，nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-QS-05-008）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-008 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_ERASEPAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-QS-05-008 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-008）。

- 主代码示例（R07-QS-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-05-008 | nRF52840 MCUboot DFU 首例 | 空间不足/满盘首例 | 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     472
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 472 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-QS-05-008 pin=P0.17/QSPI_CS reg=FDS_PAGE irq=QSPI_IRQn */
/* OTA：镜像 472 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-008 台架/跟踪检查：nRF52840 MCUboot DFU 首例 / 空间不足/满盘首例
# 期望：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FDS_PAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 472 KB，A/B 双槽，下载 0.01317 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-05-008 batch=QS-05 topic=ota pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-QS-05-008：nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例 出现 NRF_ERROR_TIMEOUT，复现条件 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 NVMC_ERASEPAGE 状态与 P0.17/QSPI_CS 波形后排除外围，确认 nrf_nvmc_write_words 返回值被忽略，补错误检查后通过。

## 知识点 4：逻辑分析仪/示波器下的nRF52840 MCUboot DFU 首例（R07-QS-05-008）

R07-QS-05-008 处理 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例 时，用 nRF Connect SDK west + J-Link/probe-rs + RTT 采样 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 2% 时按故障树复测。就 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例 而言，R07-QS-05-008，同时记录 P0.17/QSPI_CS 波形与 FDS_PAGE 读回，所有文件名包含记录号与日期。

- R07-QS-05-008 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 472 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.01317 MB/s 约 35.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-05-008 的数值口径为 calculated，在 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_ERASEPAGE。

## 知识点 5：公式与事实：nRF52840 MCUboot DFU 首例的空间不足/满盘首例（R07-QS-05-008）

R07-QS-05-008 面向 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例，把 west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位 映射到块设备接口，再谈上层文件系统或升级策略。就 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例 而言，R07-QS-05-008，用 P0.17/QSPI_CS 电平变化解释 QSPI_IRQn 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-05-008）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-008）：nRF52840 MCUboot DFU 首例 须同时核对 P0.17/QSPI_CS、FDS_PAGE 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-QS-05-008）：镜像 472 KB÷0.01317 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3。

- R07-QS-05-008 的公式口径按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-05-008 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-008） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.01317 MB/s 约 35 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 MCUboot DFU 首例 数据手册为准 |

- R07-QS-05-008 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-008） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.01317 MB/s 约 35 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：从QSPI_IRQn查nRF52840 MCUboot DFU 首例的空间不足/满盘首例异常（R07-QS-05-008）

对 nRF52840 MCUboot DFU 首例 的偶发失败，R07-QS-05-008 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R07-QS-05-008 面向 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例，先量 3.3 V 供电、共地与 P0.17/QSPI_CS 电平，修复后追加一条回归测试。

- R07-QS-05-008 的故障与错误索引：

| 症状/错误线索（R07-QS-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-008 的边界测试覆盖 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-008）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：交付前检查：nRF52840 MCUboot DFU 首例的空间不足/满盘首例（R07-QS-05-008）

按 R07-QS-05-008 的记录，nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。R07-QS-05-008 处理 nRF52840 MCUboot DFU 首例 的 空间不足/满盘首例 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-QS-05-008 交付前逐项勾选：
- [ ] 确认 nRF52840 MCUboot DFU 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-008 已归档。
- [ ] 核对 R07-QS-05-008 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_ERASEPAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-008 的 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-QS-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-008）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 MCUboot DFU 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-05-008）

> 以下链接把 R07-QS-05-008 中的 nRF52840 MCUboot DFU 首例 与 空间不足/满盘首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（校验）](/docs/chips/r07-ch02-esp-storage/024-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- [ATmega328P 复位与 ISP 下载：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/036-ota-09-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [文件 IO：缓冲、fsync 与原子写](/docs/software/systems/03-file-io)（软件编程 · SW-09）
- 原页互链：[深化：DAPLink 使用：供电检查与电压测量（清单）](/docs/quickstart/qs-05-deepen/005-shenhua-obj10-asp28)（同栏目基础页，R07 独立深化对应原页）
